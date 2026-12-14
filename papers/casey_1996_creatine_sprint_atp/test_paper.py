"""Self-contained literature validation for casey_1996_creatine_sprint_atp."""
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

def _run_fast_sprint(r, cr_mult: float, dur_min: float):
    r.resetAll()
    r["M_legs_UseDirectDrive"] = 1.0
    r["M_legs_alpha_slow"] = 0.0
    r["M_legs_u_direct"] = 1.0
    r["M_legs_UseLocalO2"] = 1.0
    r["M_legs_O2_avail"] = 0.80
    pcr0 = float(r["[M_legs_Whole_PCr]"]) * cr_mult
    cr0 = float(r["[M_legs_Whole_Cr]"]) * cr_mult
    atp0 = float(r["[M_legs_Whole_ATP]"])
    r["[M_legs_Whole_PCr]"] = pcr0
    r["[M_legs_Whole_Cr]"] = cr0
    r.timeCourseSelections = ["time", "[M_legs_Whole_ATP]", "[M_legs_Whole_PCr]", "M_legs_Whole_f_force"]
    sim = np.asarray(r.simulate(0.0, dur_min, 151), dtype=float)
    datp = atp0 - float(sim[-1, 1])
    f_int = float(np.trapezoid(sim[:, 3], sim[:, 0]))
    return datp, float(sim[-1, 2]), f_int


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    if r is None:
        r = load_global_model()
    else:
        r.resetAll()

    params = data["parameters"]
    proto = data["protocol"]
    tcr0 = float(r["[M_Whole_PCr]"]) + float(r["[M_Whole_Cr]"])
    records = [_record(data, "resting_total_creatine_mM", params["resting_total_creatine_mM"]["model_params"][0], tcr0, params["resting_total_creatine_mM"])]

    datp_pl, _, _ = _run_fast_sprint(r, 1.0, float(proto["sprint_duration_min"]))
    datp_cr, _, _ = _run_fast_sprint(r, float(proto["tcr_expansion_mult"]), float(proto["sprint_duration_min"]))
    sparing_pct = 100.0 * (datp_pl - datp_cr) / max(1e-9, datp_pl)
    records.append(_record(data, "relative_sprint_atp_loss_reduction_pct", params["relative_sprint_atp_loss_reduction_pct"]["model_params"][0], sparing_pct, params["relative_sprint_atp_loss_reduction_pct"]))
    r.resetAll()
    return records


def run_structural_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    if r is None:
        r = load_global_model()
    else:
        r.resetAll()
    proto = data["protocol"]
    datp_pl, pcr_pl, fint_pl = _run_fast_sprint(r, 1.0, float(proto["sprint_duration_min"]))
    datp_cr, pcr_cr, fint_cr = _run_fast_sprint(r, float(proto["tcr_expansion_mult"]), float(proto["sprint_duration_min"]))
    sc = data["structural_constraints"][0]
    passed = (datp_cr < datp_pl) and (pcr_cr > pcr_pl) and (fint_cr > fint_pl)
    assert passed, f"Expected Cr loading to spare ATP & boost force: dATP {datp_pl:.3f}->{datp_cr:.3f}, fint {fint_pl:.4f}->{fint_cr:.4f}"
    r.resetAll()
    return [{
        "paper_id": data["paper_id"],
        "doi": data["doi"],
        "human_verified": bool(data["human_verified"]),
        "constraint_id": sc["id"],
        "rule": sc["rule"],
        "criterion": sc["criterion"],
        "observed": f"dATP: {datp_pl:.3f}->{datp_cr:.3f} mM, end PCr: {pcr_pl:.1f}->{pcr_cr:.1f} mM, ForceInt: {fint_pl:.4f}->{fint_cr:.4f}",
        "passed": passed,
    }]


def test_casey_1996():
    run_checks()
    run_structural_checks()
