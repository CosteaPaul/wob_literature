"""Self-contained cardiovascular & training adaptation tests for Wilmore et al. (2001)."""
from pathlib import Path
from typing import Any, Dict, List
import yaml

from utils.model import load_global_model
from utils.training import (
    MODALITY_SHARES,
    TrainingProgram,
    apply_adaptation_to_metabolic_model,
    simulate_training_program,
)

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def _simulate_hr_at_50w(r, *, sv_mult: float = 1.0) -> float:
    """Simulate HERITAGE 50 W cycling on the sedentary mixed-sex cohort (58% F, 42% M, 17-65 yr)."""
    r["UseFickVO2max"] = 1.0
    r["posture_upright"] = 0.65
    r["H_SV_scale"] = 0.72 * float(sv_mult)
    r["Hb_conc"] = 13.9
    r["HR"] = float(r["H_HR_rest"])
    r["UseSegmentPowers"] = 1.0
    r["GlobalPower"] = 0.0
    for seg, sh in MODALITY_SHARES["cycling"].items():
        r[f"P_{seg}"] = 50.0 * float(sh)
    for seg in ("legs", "lower_back", "upper_back", "arms"):
        for pool in ("Slow", "Fast"):
            r[f"M_{seg}_{pool}_shortening_fraction"] = 0.35
    r.simulate(0, 10.0, 50)
    return float(r["HR"])


def run_checks(r=None) -> List[Dict[str, Any]]:
    """Validate resting HR, maximal HR, 50 W submaximal HR, and 20-wk HERITAGE VO2max."""
    data = load_numbers()
    if r is None:
        r = load_global_model()
    else:
        r.resetAll()

    cohort_cfg = data.get("cohort_baseline", {})
    prog = TrainingProgram.from_dict(data["training_program"])
    adapt_res = simulate_training_program(
        prog,
        cohort=cohort_cfg.get("category", "untrained"),
        initial_state=cohort_cfg.get("overrides") or None,
    )

    hr_50w_pre = _simulate_hr_at_50w(r)
    r.resetAll()

    observed_map = {
        "hr_rest_baseline_bpm": float(r["H_HR_rest"]),
        "hr_max_young_adult_bpm": float(r["H_HR_max"]),
        "vo2max_20wk_heritage_fold": float(adapt_res["fold_changes"]["VO2_max_scale"]),
        "hr_50w_pretraining_bpm": hr_50w_pre,
    }

    records: List[Dict[str, Any]] = []
    for pkey, obs_val in observed_map.items():
        spec = data["parameters"][pkey]
        lo, hi = float(spec["confidence_interval"][0]), float(spec["confidence_interval"][1])
        passed = lo <= obs_val <= hi
        assert passed, f"[wilmore_2001_heritage_hr_bp] {pkey}={obs_val:.3f} outside [{lo}, {hi}]"
        records.append({
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "param_key": pkey,
            "model_param": spec["model_params"][0],
            "model_value": obs_val,
            "unit": spec["unit"],
            "reported_value": spec["reported_value"],
            "reported_se": spec["reported_se"],
            "ci_min": lo,
            "ci_max": hi,
            "passed": passed,
            "description": spec["description"],
        })

    r.resetAll()
    return records


def run_structural_checks(r=None) -> List[Dict[str, Any]]:
    """Validate 50 W submaximal HR reduction and resting HR vs VO2max decoupling."""
    data = load_numbers()
    if r is None:
        r = load_global_model()
    else:
        r.resetAll()

    cohort_cfg = data.get("cohort_baseline", {})
    prog = TrainingProgram.from_dict(data["training_program"])
    adapt_res = simulate_training_program(
        prog,
        cohort=cohort_cfg.get("category", "untrained"),
        initial_state=cohort_cfg.get("overrides") or None,
    )

    hr_rest_pre = float(r["H_HR_rest"])
    hr_50w_pre = _simulate_hr_at_50w(r)

    r.resetAll()
    apply_adaptation_to_metabolic_model(adapt_res, r_fast=r)
    hr_rest_post = float(r["H_HR_rest"])
    hr_50w_post = _simulate_hr_at_50w(r, sv_mult=float(adapt_res["final_state"]["SV_scale"]))

    vo2_fold = float(adapt_res["fold_changes"]["VO2_max_scale"])
    sc1, sc2 = data["structural_constraints"]

    passed_1 = hr_50w_post < hr_50w_pre
    passed_2 = (abs(hr_rest_post - hr_rest_pre) <= 5.0) and (vo2_fold >= 1.15)
    assert passed_1, f"Expected HR@50W to drop post-training ({hr_50w_pre:.1f} -> {hr_50w_post:.1f})"
    assert passed_2, f"Expected |ΔHR_rest| <= 5.0 and VO2max >= 1.15 (got {hr_rest_post-hr_rest_pre:+.1f}, {vo2_fold:.3f})"

    r.resetAll()
    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": sc1["id"],
            "rule": sc1["rule"],
            "criterion": sc1["criterion"],
            "observed": f"HR@50W: {hr_50w_pre:.1f} -> {hr_50w_post:.1f} bpm ({hr_50w_post - hr_50w_pre:+.1f} bpm)",
            "passed": passed_1,
        },
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": sc2["id"],
            "rule": sc2["rule"],
            "criterion": sc2["criterion"],
            "observed": f"ΔHR_rest={hr_rest_post - hr_rest_pre:+.1f} bpm, VO2_max_scale={vo2_fold:.3f}x",
            "passed": passed_2,
        },
    ]


def test_wilmore_2001():
    run_checks()
    run_structural_checks()
