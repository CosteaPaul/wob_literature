"""Self-contained literature validation for jones_2008_31p_mrs_critical_power."""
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

def _locate_cp_w(r) -> float:
    # Single-leg / quadriceps knee-extension protocol: isolate M_legs power where M_legs interstitial/intracellular steady state bifurcates
    p_grid = np.linspace(80.0, 130.0, 16)
    lacs = []
    for p in p_grid:
        r.resetAll()
        r["UseSegmentPowers"] = 1.0
        r["P_legs"] = float(p)
        r["P_lower_back"] = 0.0
        r["P_upper_back"] = 0.0
        r["P_arms"] = 0.0
        r.simulate(0.0, 15.0, 61)
        lacs.append(float(r["M_legs_Lac_intra"]))
    return float(np.interp(10.0, np.asarray(lacs), p_grid))


def _set_knee_ext(r, p_legs: float) -> None:
    r["UseSegmentPowers"] = 1.0
    r["P_legs"] = float(p_legs)
    r["P_lower_back"] = 0.0
    r["P_upper_back"] = 0.0
    r["P_arms"] = 0.0


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    if r is None:
        r = load_global_model()
    else:
        r.resetAll()

    params = data["parameters"]
    p_cp = _locate_cp_w(r)

    r.resetAll()
    pcr0 = float(r["M_legs_PCr_total"])
    pi0 = float(r["M_legs_Pi_total"])
    _set_knee_ext(r, 0.90 * p_cp)
    r.simulate(0.0, 20.0, 101)
    pcr_sub = 100.0 * float(r["M_legs_PCr_total"]) / pcr0
    pi_sub = 100.0 * float(r["M_legs_Pi_total"]) / pi0

    r.resetAll()
    _set_knee_ext(r, 1.10 * p_cp)
    r.simulate(0.0, 15.0, 101)
    pcr_sup = 100.0 * float(r["M_legs_PCr_total"]) / pcr0

    records = [
        _record(data, "sub_cp_end_pcr_pct_baseline", params["sub_cp_end_pcr_pct_baseline"]["model_params"][0], pcr_sub, params["sub_cp_end_pcr_pct_baseline"]),
        _record(data, "sub_cp_end_pi_pct_baseline", params["sub_cp_end_pi_pct_baseline"]["model_params"][0], pi_sub, params["sub_cp_end_pi_pct_baseline"]),
        _record(data, "supra_cp_end_pcr_pct_baseline", params["supra_cp_end_pcr_pct_baseline"]["model_params"][0], pcr_sup, params["supra_cp_end_pcr_pct_baseline"]),
    ]
    r.resetAll()
    return records


def run_structural_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    if r is None:
        r = load_global_model()
    else:
        r.resetAll()
    p_cp = _locate_cp_w(r)
    r.resetAll()
    pcr0 = float(r["M_legs_PCr_total"])

    _set_knee_ext(r, 0.90 * p_cp)
    r.simulate(0.0, 3.0, 41)
    pcr_sub_3 = 100.0 * float(r["M_legs_PCr_total"]) / pcr0
    r.simulate(3.0, 20.0, 81)
    pcr_sub_20 = 100.0 * float(r["M_legs_PCr_total"]) / pcr0

    r.resetAll()
    _set_knee_ext(r, 1.10 * p_cp)
    r.simulate(0.0, 3.0, 41)
    pcr_sup_3 = 100.0 * float(r["M_legs_PCr_total"]) / pcr0
    r.simulate(3.0, 15.0, 81)
    pcr_sup_15 = 100.0 * float(r["M_legs_PCr_total"]) / pcr0

    sc = data["structural_constraints"][0]
    passed = (abs(pcr_sub_20 - pcr_sub_3) < 6.0) and ((pcr_sup_3 - pcr_sup_15) > 15.0)
    assert passed, f"CP bifurcation failed: <CP 3->20m {pcr_sub_3:.1f}%->{pcr_sub_20:.1f}%, >CP 3->15m {pcr_sup_3:.1f}%->{pcr_sup_15:.1f}%"
    r.resetAll()
    return [{
        "paper_id": data["paper_id"],
        "doi": data["doi"],
        "human_verified": bool(data["human_verified"]),
        "constraint_id": sc["id"],
        "rule": sc["rule"],
        "criterion": sc["criterion"],
        "observed": f"<CP: {pcr_sub_3:.1f}% -> {pcr_sub_20:.1f}% | >CP: {pcr_sup_3:.1f}% -> {pcr_sup_15:.1f}%",
        "passed": passed,
    }]


def test_jones_2008():
    run_checks()
    run_structural_checks()
