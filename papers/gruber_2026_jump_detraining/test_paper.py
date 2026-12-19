"""Validation tests for Gruber et al. (2026, Front Sports Act Living, DOI 10.3389/fspor.2026.1746624)."""
from pathlib import Path
from typing import Any, Dict, List
import yaml

from wob_physio.training import TrainingProgram, simulate_training_program

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    cb = data.get("cohort_baseline", {})
    cohort = cb.get("category", "sedentary")
    overrides = cb.get("overrides") or {}
    progs = data["training_programs"]

    prog_train = TrainingProgram.from_dict(progs["jump_8wk"])
    res_post0 = simulate_training_program(prog_train, cohort=cohort, initial_state=overrides or None)

    prog_full = TrainingProgram.from_dict(progs["jump_and_detrain"])
    res_post63 = simulate_training_program(prog_full, cohort=cohort, initial_state=overrides or None)

    init_vo2 = float(res_post0["initial_state"]["VO2_max_scale"])
    init_mvc = float(res_post0["initial_state"]["legs_Strength_1RM"])

    post0_vo2 = float(res_post0["final_state"]["VO2_max_scale"]) / init_vo2
    post63_vo2 = float(res_post63["final_state"]["VO2_max_scale"]) / init_vo2
    post0_mvc = float(res_post0["final_state"]["legs_Strength_1RM"]) / init_mvc

    observed_map = {
        "post0_vo2peak_fold": post0_vo2,
        "post63_vo2peak_fold": post63_vo2,
        "post0_leg_mvc_fold": post0_mvc,
    }

    records: List[Dict[str, Any]] = []
    for pkey, obs_val in observed_map.items():
        spec = data["parameters"][pkey]
        lo, hi = float(spec["confidence_interval"][0]), float(spec["confidence_interval"][1])
        records.append({
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "param_key": pkey,
            "model_param": spec["model_params"][0],
            "model_value": obs_val,
            "unit": spec["unit"],
            "reported_value": spec["reported_value"],
            "reported_se": spec.get("reported_se"),
            "ci_min": lo,
            "ci_max": hi,
            "passed": lo <= obs_val <= hi,
            "description": spec["description"],
        })
    return records


def run_structural_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    recs = {x["param_key"]: x["model_value"] for x in run_checks(r=r)}
    p0_vo2 = recs["post0_vo2peak_fold"]
    p63_vo2 = recs["post63_vo2peak_fold"]
    passed = (p0_vo2 < 1.15) and (p63_vo2 <= p0_vo2 + 0.02)
    sc = data["structural_constraints"][0]
    return [{
        "paper_id": data["paper_id"],
        "doi": data["doi"],
        "human_verified": bool(data["human_verified"]),
        "constraint_id": sc["id"],
        "rule": sc["rule"],
        "criterion": sc["criterion"],
        "observed": f"Post+0 VO2={p0_vo2:.3f}x, Post+63 VO2={p63_vo2:.3f}x",
        "passed": passed,
    }]


def test_gruber_2026_jump_detraining():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]" for x in recs if not x["passed"]]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)
