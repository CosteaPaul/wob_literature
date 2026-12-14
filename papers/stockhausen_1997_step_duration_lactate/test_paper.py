"""Self-contained literature validation for stockhausen_1997_step_duration_lactate."""
from pathlib import Path
from typing import Any, Dict, List
import numpy as np
import yaml
from wob_physio.training import MODALITY_SHARES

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

def _run_graded_protocol(r, powers, step_min: float) -> float:
    r.resetAll()
    r["HR"] = float(r["H_HR_rest"])
    r["GlobalPower"] = 0.0
    r.simulate(0.0, 10.0, 31)
    r["UseSegmentPowers"] = 1.0
    previous = None
    for pw in powers:
        for seg, share in MODALITY_SHARES["cycling"].items():
            r[f"P_{seg}"] = float(pw) * share
        r.simulate(0.0, float(step_min), 41)
        lac = float(r["[B_lactate]"])
        if previous is not None and previous[0] < 4.0 <= lac:
            return float(np.interp(4.0, [previous[0], lac], [previous[1], pw]))
        previous = lac, pw
    raise AssertionError(f"No 4 mM crossing in {step_min}-minute cycling stages: last sample {previous}")


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    if r is None:
        r = load_global_model()
    else:
        r.resetAll()

    params = data["parameters"]
    proto = data["protocol"]
    records = [_record(data, "f_blood_to_musc", "f_blood_to_musc", float(r["f_blood_to_musc"]), params["f_blood_to_musc"])]

    p4_short = _run_graded_protocol(r, proto["step_powers_w"], proto["short_step_min"])
    p4_long = _run_graded_protocol(r, proto["step_powers_w"], proto["long_step_min"])
    records.append(_record(data, "p4mM_overestimation_short_vs_long_step_W", params["p4mM_overestimation_short_vs_long_step_W"]["model_params"][0], p4_short - p4_long, params["p4mM_overestimation_short_vs_long_step_W"]))
    r.resetAll()
    return records


def test_stockhausen_1997():
    run_checks()
