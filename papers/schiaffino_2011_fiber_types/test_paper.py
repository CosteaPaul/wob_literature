"""Self-contained literature tests for Schiaffino & Reggiani (2011)."""
from pathlib import Path
from typing import Any, Dict, List
import yaml

from utils.model import load_global_model

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def run_checks(r=None) -> List[Dict[str, Any]]:
    """Validate mitochondrial densities, Ca2+ affinity, and limb fiber compositions."""
    data = load_numbers()
    if r is None:
        r = load_global_model()
    else:
        r.resetAll()

    results: List[Dict[str, Any]] = []
    params = data["parameters"]

    for key in (
        "Slow_N_mito",
        "Fast_N_mito",
        "troponin_K_Ca",
        "legs_alpha_slow",
        "upper_back_alpha_slow",
        "arms_alpha_slow",
    ):
        spec = params[key]
        lo, hi = float(spec["confidence_interval"][0]), float(spec["confidence_interval"][1])
        for mp in spec["model_params"]:
            val = float(r[mp])
            passed = lo <= val <= hi
            assert passed, f"[schiaffino_2011_fiber_types] {mp}={val:.4g} outside [{lo}, {hi}]"
            results.append({
                "paper_id": data["paper_id"],
                "doi": data["doi"],
                "human_verified": bool(data["human_verified"]),
                "param_key": key,
                "model_param": mp,
                "model_value": val,
                "unit": spec["unit"],
                "reported_value": spec["reported_value"],
                "reported_se": spec["reported_se"],
                "ci_min": lo,
                "ci_max": hi,
                "passed": passed,
                "description": spec["description"],
            })

    r_spec = params["slow_to_fast_mito_ratio"]
    lo_r, hi_r = float(r_spec["confidence_interval"][0]), float(r_spec["confidence_interval"][1])
    ratio = float(r[r_spec["numerator"]]) / float(r[r_spec["denominator"]])
    passed = lo_r <= ratio <= hi_r
    assert passed, f"[schiaffino_2011_fiber_types] Slow/Fast N_mito ratio={ratio:.2f} outside [{lo_r}, {hi_r}]"
    results.append({
        "paper_id": data["paper_id"],
        "doi": data["doi"],
        "human_verified": bool(data["human_verified"]),
        "param_key": "slow_to_fast_mito_ratio",
        "model_param": r_spec["model_params"][0],
        "model_value": ratio,
        "unit": r_spec["unit"],
        "reported_value": r_spec["reported_value"],
        "reported_se": r_spec["reported_se"],
        "ci_min": lo_r,
        "ci_max": hi_r,
        "passed": passed,
        "description": r_spec["description"],
    })
    return results


def test_schiaffino_2011():
    run_checks()
