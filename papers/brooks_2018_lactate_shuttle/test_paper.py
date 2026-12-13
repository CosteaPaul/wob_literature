"""Self-contained literature tests for Brooks (2018) Lactate Shuttle Theory."""
from pathlib import Path
from typing import Any, Dict, List
import yaml

try:
    from wob_physio.model import load_global_model
except ImportError:
    from utils.model import load_global_model

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def run_checks(r=None) -> List[Dict[str, Any]]:
    """Validate intracellular and systemic MCT1/MCT4 lactate shuttle parameters."""
    data = load_numbers()
    if r is None:
        r = load_global_model()
    else:
        r.resetAll()

    results: List[Dict[str, Any]] = []
    params = data["parameters"]

    for key, spec in params.items():
        lo, hi = float(spec["confidence_interval"][0]), float(spec["confidence_interval"][1])
        for mp in spec["model_params"]:
            val = float(r[mp])
            passed = lo <= val <= hi
            assert passed, f"[brooks_2018_lactate_shuttle] {mp}={val:.4g} outside [{lo}, {hi}]"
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

    # Fast-fiber MCT4 extrusion capacity exceeds Slow-fiber MCT1 exchange capacity
    assert float(r["M_Vmax_mct4_fast"]) > float(r["M_Vmax_mct1_slow"])
    return results


def test_brooks_2018():
    run_checks()
