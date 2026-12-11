"""Self-contained literature validation for sahlin_1987_step_phosphates_lactate."""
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

def _sim_stage(r, power_w: float, dur_min: float):
    r.resetAll()
    pcr0 = float(r["M_legs_PCr_total"])
    r["GlobalPower"] = float(power_w)
    r.simulate(0.0, float(dur_min), 81)
    pcr_end = float(r["M_legs_PCr_total"])
    drop_pct = 100.0 * (pcr0 - pcr_end) / pcr0
    lac_end = float(r["M_legs_Lac_intra"])
    return drop_pct, lac_end


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    if r is None:
        r = load_global_model()
    else:
        r.resetAll()

    params = data["parameters"]
    proto = data["protocol"]
    drop40, lac40 = _sim_stage(r, proto["power_40_w"], 10.0)
    drop100, _ = _sim_stage(r, proto["power_100_w"], 4.8)

    records = [
        _record(data, "pcr_drop_40pct_vo2max_pct", params["pcr_drop_40pct_vo2max_pct"]["model_params"][0], drop40, params["pcr_drop_40pct_vo2max_pct"]),
        _record(data, "muscle_lac_40pct_mM", params["muscle_lac_40pct_mM"]["model_params"][0], lac40, params["muscle_lac_40pct_mM"]),
        _record(data, "pcr_drop_100pct_vo2max_pct", params["pcr_drop_100pct_vo2max_pct"]["model_params"][0], drop100, params["pcr_drop_100pct_vo2max_pct"]),
    ]
    r.resetAll()
    return records


def run_structural_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    if r is None:
        r = load_global_model()
    else:
        r.resetAll()
    proto = data["protocol"]
    d40, l40 = _sim_stage(r, proto["power_40_w"], 10.0)
    d75, l75 = _sim_stage(r, proto["power_75_w"], 10.0)
    d100, l100 = _sim_stage(r, proto["power_100_w"], 4.8)
    sc = data["structural_constraints"][0]
    passed = (d40 < d75 < d100) and (l40 < l75 < l100)
    assert passed, f"Expected monotonic step progression: dPCr%={d40:.1f},{d75:.1f},{d100:.1f}; Lac={l40:.1f},{l75:.1f},{l100:.1f}"
    r.resetAll()
    return [{
        "paper_id": data["paper_id"],
        "doi": data["doi"],
        "human_verified": bool(data["human_verified"]),
        "constraint_id": sc["id"],
        "rule": sc["rule"],
        "criterion": sc["criterion"],
        "observed": f"dPCr%: {d40:.1f}% -> {d75:.1f}% -> {d100:.1f}%; Lac_intra: {l40:.1f} -> {l75:.1f} -> {l100:.1f} mM",
        "passed": passed,
    }]


def test_sahlin_1987():
    run_checks()
    run_structural_checks()
