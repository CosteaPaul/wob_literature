"""Self-contained literature validation for bergman_1999_training_lactate_kinetics."""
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

from wob_physio.training import (
    MODALITY_SHARES,
    TrainingProgram,
    apply_adaptation_to_metabolic_model,
    simulate_training_program,
)


def _set_cycling_power(r, total_w: float) -> None:
    shares = MODALITY_SHARES["cycling"]
    r["UseSegmentPowers"] = 1.0
    for seg, sh in shares.items():
        r[f"P_{seg}"] = float(sh) * float(total_w)


def _eval_bergman_states(r, data: Dict[str, Any]):
    prog = TrainingProgram.from_dict(data["training_program"])
    adapt_res = simulate_training_program(prog, cohort="untrained")
    p_abt = float(data["protocol"]["pre_65pct_power_w"])
    vo2_fold = float(adapt_res["fold_changes"]["VO2_max_scale"])
    p_rlt = p_abt * vo2_fold

    apply_adaptation_to_metabolic_model(adapt_res["initial_state"], r_fast=r)
    _set_cycling_power(r, p_abt)
    r.simulate(0.0, 20.0, 81)
    lac_pre = float(r["[B_lactate]"])

    r.resetAll()
    apply_adaptation_to_metabolic_model(adapt_res, r_fast=r)
    _set_cycling_power(r, p_abt)
    r.simulate(0.0, 20.0, 81)
    lac_abt = float(r["[B_lactate]"])

    r.resetAll()
    apply_adaptation_to_metabolic_model(adapt_res, r_fast=r)
    _set_cycling_power(r, p_rlt)
    r.simulate(0.0, 20.0, 81)
    lac_rlt = float(r["[B_lactate]"])
    return lac_pre, lac_abt, lac_rlt, p_rlt


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    if r is None:
        r = load_global_model()
    else:
        r.resetAll()

    params = data["parameters"]
    lac_pre, lac_abt, lac_rlt, _ = _eval_bergman_states(r, data)
    abt_drop = 100.0 * (lac_pre - lac_abt) / max(1e-6, lac_pre)
    rlt_drop = 100.0 * (lac_pre - lac_rlt) / max(1e-6, lac_pre)

    records = [
        _record(data, "abt_lactate_reduction_pct", params["abt_lactate_reduction_pct"]["model_params"][0], abt_drop, params["abt_lactate_reduction_pct"]),
        _record(data, "rlt_lactate_reduction_pct", params["rlt_lactate_reduction_pct"]["model_params"][0], rlt_drop, params["rlt_lactate_reduction_pct"]),
    ]
    r.resetAll()
    return records


def run_structural_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    if r is None:
        r = load_global_model()
    else:
        r.resetAll()
    lac_pre, lac_abt, lac_rlt, p_rlt = _eval_bergman_states(r, data)
    sc = data["structural_constraints"][0]
    passed = lac_abt < lac_rlt < lac_pre
    assert passed, f"Expected ABT < RLT < Pre: got Pre={lac_pre:.2f}, ABT={lac_abt:.2f}, RLT(@{p_rlt:.1f}W)={lac_rlt:.2f}"
    r.resetAll()
    return [{
        "paper_id": data["paper_id"],
        "doi": data["doi"],
        "human_verified": bool(data["human_verified"]),
        "constraint_id": sc["id"],
        "rule": sc["rule"],
        "criterion": sc["criterion"],
        "observed": f"Pre(150W)={lac_pre:.2f} mM -> Post ABT(150W)={lac_abt:.2f} mM, Post RLT({p_rlt:.1f}W)={lac_rlt:.2f} mM",
        "passed": passed,
    }]


def test_bergman_1999():
    run_checks()
    run_structural_checks()
