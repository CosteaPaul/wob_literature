"""Self-contained literature validation for jeneson_1996_adp_cooperativity."""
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
    for pkey in ("n_H_ADP", "Km_ADP"):
        spec = params[pkey]
        for mp in spec["model_params"]:
            records.append(_record(data, pkey, mp, float(r[mp]), spec))

    # Measure isolated Hill slope of M_legs_Whole_j_mito across [24..80 uM] [ADP] at non-limiting Pi & PDHa=1
    r.resetAll()
    r["M_legs_UseLocalO2"] = 1.0
    r["M_legs_O2_avail"] = 1.0
    r["[M_legs_Whole_Pi]"] = 10.0
    r["M_legs_Whole_PDHa"] = 1.0
    adp_grid = np.linspace(0.024, 0.080, 9)
    j_vals = []
    for a in adp_grid:
        r["[M_legs_Whole_ADP]"] = float(a)
        j_vals.append(float(r["M_legs_Whole_j_mito"]))
    vmax = float(r["M_legs_Whole_j_basal_eq"]) + float(r["M_legs_Whole_v_mito_unit"]) * (10.0 / (10.0 + float(r["M_legs_Whole_Km_Pi"])))
    y_hill = np.log(np.asarray(j_vals) / (vmax - np.asarray(j_vals)))
    n_app = float(np.polyfit(np.log(adp_grid), y_hill, 1)[0])
    records.append(_record(data, "apparent_hill_slope_in_vivo", params["apparent_hill_slope_in_vivo"]["model_params"][0], n_app, params["apparent_hill_slope_in_vivo"]))
    r.resetAll()
    return records


def test_jeneson_1996():
    run_checks()
