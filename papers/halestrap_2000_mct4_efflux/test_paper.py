"""Self-contained literature validation for halestrap_2000_mct4_efflux."""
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
    records: List[Dict[str, Any]] = []
    for pkey in ("Km_MCT1", "Km_MCT4"):
        spec = params[pkey]
        for mp in spec["model_params"]:
            records.append(_record(data, pkey, mp, float(r[mp]), spec))

    ratio = float(r["M_legs_Km_MCT4"]) / float(r["M_legs_Km_MCT1"])
    records.append(_record(data, "mct4_to_mct1_km_ratio", "M_legs_Km_MCT4 / M_legs_Km_MCT1", ratio, params["mct4_to_mct1_km_ratio"]))
    r.resetAll()
    return records


def test_halestrap_2000():
    run_checks()
