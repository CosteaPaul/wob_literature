"""Validation tests for Bruseghini et al. (2020, IJERPH) HIIT vs MICT in older men."""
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
    cohort = cohort_cfg.get("category", "recreationally_active")
    overrides = cohort_cfg.get("overrides") or None
    progs = data["training_programs"]

    res_hiit = simulate_training_program(
        TrainingProgram.from_dict(progs["hiit"]), cohort=cohort, initial_state=overrides
    )
    res_mict = simulate_training_program(
        TrainingProgram.from_dict(progs["mict"]), cohort=cohort, initial_state=overrides
    )

    hiit_fold = float(res_hiit["final_state"]["VO2_max_scale"]) / float(
        res_hiit["initial_state"]["VO2_max_scale"]
    )
    mict_fold = float(res_mict["final_state"]["VO2_max_scale"]) / float(
        res_mict["initial_state"]["VO2_max_scale"]
    )

    observed_map = {
        "hiit_vo2max_fold": hiit_fold,
        "mict_vo2max_fold": mict_fold,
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
    hiit_f = recs["hiit_vo2max_fold"]
    mict_f = recs["mict_vo2max_fold"]
    passed = (hiit_f > 1.01) and (mict_f > 1.01)
    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": data["structural_constraints"][0]["id"],
            "rule": data["structural_constraints"][0]["rule"],
            "criterion": data["structural_constraints"][0]["criterion"],
            "observed": f"HIIT_VO2_fold={hiit_f:.4f}, MICT_VO2_fold={mict_f:.4f}",
            "passed": passed,
        }
    ]


def test_bruseghini_2020_older_hiit_mict():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [
        f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]"
        for x in recs
        if not x["passed"]
    ]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)
