"""Validation tests for Grégoire et al. (2019, Front Physiol) concurrent training in older adults."""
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
    cohort_cfg = data.get("cohort_baseline", {})
    cohort = cohort_cfg.get("category", "sedentary")
    overrides = cohort_cfg.get("overrides") or None
    progs = data["training_programs"]

    res_lbs = simulate_training_program(
        TrainingProgram.from_dict(progs["lbs_a"]), cohort=cohort, initial_state=overrides
    )
    res_ubs = simulate_training_program(
        TrainingProgram.from_dict(progs["ubs_a"]), cohort=cohort, initial_state=overrides
    )
    res_gma = simulate_training_program(
        TrainingProgram.from_dict(progs["gma"]), cohort=cohort, initial_state=overrides
    )

    observed_map = {
        "lbs_a_vo2peak_fold": float(res_lbs["final_state"]["VO2_max_scale"])
        / float(res_lbs["initial_state"]["VO2_max_scale"]),
        "ubs_a_vo2peak_fold": float(res_ubs["final_state"]["VO2_max_scale"])
        / float(res_ubs["initial_state"]["VO2_max_scale"]),
        "gma_vo2peak_fold": float(res_gma["final_state"]["VO2_max_scale"])
        / float(res_gma["initial_state"]["VO2_max_scale"]),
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
    lbs_f = recs["lbs_a_vo2peak_fold"]
    ubs_f = recs["ubs_a_vo2peak_fold"]
    gma_f = recs["gma_vo2peak_fold"]
    passed = (lbs_f > gma_f + 0.03) and (ubs_f > gma_f + 0.03)
    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": data["structural_constraints"][0]["id"],
            "rule": data["structural_constraints"][0]["rule"],
            "criterion": data["structural_constraints"][0]["criterion"],
            "observed": f"LBS-A={lbs_f:.4f}, UBS-A={ubs_f:.4f}, GMA={gma_f:.4f}",
            "passed": passed,
        }
    ]


def test_gregoire_2019_older_concurrent():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [
        f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]"
        for x in recs
        if not x["passed"]
    ]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)
