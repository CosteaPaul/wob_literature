"""Self-contained literature validation for gertz_1988_myocardial_lactate_exercise."""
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
    spread_label = (
        f"SE {spec['reported_se']}" if spec.get("reported_se") is not None
        else f"SD {spec.get('reported_sd')}"
    )
    assert passed, (
        f"[{data['paper_id']}] {pkey} ({mparam})={val:.4g} {spec['unit']} outside [{lo}, {hi}] "
        f"(reported {spec['reported_value']} +/- {spread_label})"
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
        "reported_se": spec.get("reported_se"),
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

    r.resetAll()
    r["HR"] = float(r["H_HR_rest"])
    r["GlobalPower"] = 0.0
    r.simulate(0.0, 15.0, 61)
    blac_rest = float(r["[B_lactate]"])
    j_rest = float(r["J_import"])

    r["GlobalPower"] = float(proto["exercise_40pct_power_w"])
    r.simulate(0.0, float(proto["duration_min"]), 51)
    blac_ex = float(r["[B_lactate]"])
    j_ex = float(r["J_import"])

    records = [
        _record(data, "resting_blood_lactate_mM", params["resting_blood_lactate_mM"]["model_params"][0], blac_rest, params["resting_blood_lactate_mM"]),
        _record(data, "exercise_blood_lactate_mM_5_10min", params["exercise_blood_lactate_mM_5_10min"]["model_params"][0], blac_ex, params["exercise_blood_lactate_mM_5_10min"]),
        _record(data, "myocardial_lactate_uptake_fold_40pct", params["myocardial_lactate_uptake_fold_40pct"]["model_params"][0], j_ex / max(1e-6, j_rest), params["myocardial_lactate_uptake_fold_40pct"]),
    ]
    r.resetAll()
    return records


def test_gertz_1988():
    run_checks()
