"""Self-contained literature validation for coyle_1988_fiber_type_lactate_step."""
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

def _sim_coyle_group(r, alpha_s: float, proto: Dict[str, Any]) -> float:
    r.resetAll()
    r["VO2_max_cap"] = float(proto["vo2max_cap_L_min"])
    for seg in ("M", "M_legs", "M_lower_back", "M_upper_back", "M_arms"):
        r[f"{seg}_mito_scale"] = float(proto["trained_mito_scale"])
    r["M_legs_alpha_slow"] = float(alpha_s)
    r["GlobalPower"] = float(proto["submax_power_w"])
    r.simulate(0.0, 15.0, 81)
    return float(r["[B_lactate]"])


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    if r is None:
        r = load_global_model()
    else:
        r.resetAll()

    params = data["parameters"]
    proto = data["protocol"]
    records = [_record(data, "legs_alpha_slow_reference", "M_legs_alpha_slow", float(r["M_legs_alpha_slow"]), params["legs_alpha_slow_reference"])]

    lac_low = _sim_coyle_group(r, proto["alpha_slow_low"], proto)
    lac_high = _sim_coyle_group(r, proto["alpha_slow_high"], proto)
    records.append(_record(data, "group_L_over_H_blood_lactate_ratio", params["group_L_over_H_blood_lactate_ratio"]["model_params"][0], lac_low / max(1e-6, lac_high), params["group_L_over_H_blood_lactate_ratio"]))
    r.resetAll()
    return records


def test_coyle_1988():
    run_checks()


def test_fixed_vo2max_does_not_remove_fiber_type_lactate_spread():
    from wob_physio.acute import AcuteStep, simulate_acute_mc

    proto = load_numbers()["protocol"]
    result = simulate_acute_mc(
        [AcuteStep(proto["submax_power_w"], 15.0)],
        {
            "VO2_max_cap": [proto["vo2max_cap_L_min"]] * 2,
            "M_legs_mito_scale": [proto["trained_mito_scale"]] * 2,
            "M_lower_back_mito_scale": [proto["trained_mito_scale"]] * 2,
            "M_upper_back_mito_scale": [proto["trained_mito_scale"]] * 2,
            "M_arms_mito_scale": [proto["trained_mito_scale"]] * 2,
            "M_legs_alpha_slow": [proto["alpha_slow_low"], proto["alpha_slow_high"]],
        },
    )
    low, high = result["samples"][:, 0, 0]
    assert low > high
