"""Self-contained literature validation for sjogaard_1982_muscle_fluid_spaces."""
from pathlib import Path
from typing import Any, Dict, List
import numpy as np
import yaml

try:
    from wob_physio.model import load_global_model
except ImportError:
    from utils.model import load_global_model

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def _record(data: Dict[str, Any], pkey: str, mparam: str, val: float, spec: Dict[str, Any]) -> Dict[str, Any]:
    lo, hi = float(spec["confidence_interval"][0]), float(spec["confidence_interval"][1])
    passed = lo <= val <= hi
    assert passed, (
        f"[{data['paper_id']}] {pkey} ({mparam})={val:.4g} {spec['unit']} outside [{lo}, {hi}] "
        f"(reported {spec['reported_value']} +/- {spec['reported_se']})"
    )
    return {
        "paper_id": data["paper_id"],
        "doi": data["doi"],
        "human_verified": bool(data["human_verified"]),
        "param_key": pkey,
        "model_param": mparam,
        "model_value": float(val),
        "unit": spec["unit"],
        "reported_value": spec["reported_value"],
        "reported_se": spec["reported_se"],
        "ci_min": lo,
        "ci_max": hi,
        "passed": passed,
        "description": spec["description"],
    }

def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    if r is None:
        r = load_global_model()
    else:
        r.resetAll()

    params = data["parameters"]
    proto = data["protocol"]
    records: List[Dict[str, Any]] = []
    for mp in params["f_interstitial"]["model_params"]:
        records.append(_record(data, "f_interstitial", mp, float(r[mp]), params["f_interstitial"]))

    # Simulate 3 x 3 min intense cycling at ~120% VO2max (leg-dominant cycling workload)
    r.resetAll()
    r["UseSegmentPowers"] = 1.0
    p_tot = float(proto["bout_power_w"])
    for b in range(int(proto["n_bouts"])):
        r["P_legs"] = 0.54 * p_tot
        r["P_lower_back"] = 0.20 * p_tot
        r["P_upper_back"] = 0.15 * p_tot
        r["P_arms"] = 0.11 * p_tot
        r.simulate(0.0, float(proto["bout_min"]), 61)
        if b < int(proto["n_bouts"]) - 1:
            for seg in ("P_legs", "P_lower_back", "P_upper_back", "P_arms"):
                r[seg] = 0.0
            r.simulate(0.0, float(proto["rest_min"]), 31)

    lac_i = float(r["M_legs_Lac_intra"])
    lac_e = float(r["[M_legs_lactate]"])
    ratio = lac_i / max(1e-6, lac_e)

    records.append(_record(data, "vl_intracellular_lactate_120pct_mM", params["vl_intracellular_lactate_120pct_mM"]["model_params"][0], lac_i, params["vl_intracellular_lactate_120pct_mM"]))
    records.append(_record(data, "vl_interstitial_lactate_120pct_mM", params["vl_interstitial_lactate_120pct_mM"]["model_params"][0], lac_e, params["vl_interstitial_lactate_120pct_mM"]))
    records.append(_record(data, "intra_to_interstitial_lactate_ratio", params["intra_to_interstitial_lactate_ratio"]["model_params"][0], ratio, params["intra_to_interstitial_lactate_ratio"]))
    r.resetAll()
    return records


def test_sjogaard_1982():
    run_checks()
