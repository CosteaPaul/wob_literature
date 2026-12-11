"""Validation tests for Hickson (1980, EJAP, PMID 7193134) concurrent training interference."""
from pathlib import Path
from typing import Any, Dict, List
import yaml

from wob_physio.training import TrainingProgram, simulate_training_program

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def _run_all(data: Dict[str, Any]):
    cohort = data.get("cohort_baseline", {}).get("category", "recreationally_active")
    return {
        k: simulate_training_program(TrainingProgram.from_dict(spec), cohort=cohort)
        for k, spec in data["training_programs"].items()
    }


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    res = _run_all(data)

    e_vo2 = float(res["E_only"]["final_state"]["VO2_max_scale"]) / float(res["E_only"]["initial_state"]["VO2_max_scale"])
    se_vo2 = float(res["SE_concurrent"]["final_state"]["VO2_max_scale"]) / float(res["SE_concurrent"]["initial_state"]["VO2_max_scale"])
    s_vo2 = float(res["S_only"]["final_state"]["VO2_max_scale"]) / float(res["S_only"]["initial_state"]["VO2_max_scale"])

    observed_map = {
        "e_only_vo2max_fold": e_vo2,
        "se_concurrent_vo2max_fold": se_vo2,
        "s_only_vo2max_fold": s_vo2,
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
            "reported_se": spec["reported_se"],
            "ci_min": lo,
            "ci_max": hi,
            "passed": lo <= obs_val <= hi,
            "description": spec["description"],
        })
    return records


def run_structural_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    res = _run_all(data)

    s_1rm_gain = float(res["S_only"]["final_state"]["legs_Strength_1RM"]) / float(res["S_only"]["initial_state"]["legs_Strength_1RM"]) - 1.0
    se_1rm_gain = float(res["SE_concurrent"]["final_state"]["legs_Strength_1RM"]) / float(res["SE_concurrent"]["initial_state"]["legs_Strength_1RM"]) - 1.0
    e_vo2 = float(res["E_only"]["final_state"]["VO2_max_scale"]) / float(res["E_only"]["initial_state"]["VO2_max_scale"])
    se_vo2 = float(res["SE_concurrent"]["final_state"]["VO2_max_scale"]) / float(res["SE_concurrent"]["initial_state"]["VO2_max_scale"])

    passed = (se_1rm_gain < 0.80 * s_1rm_gain) and (abs(se_vo2 - e_vo2) < 0.04)
    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": data["structural_constraints"][0]["id"],
            "rule": data["structural_constraints"][0]["rule"],
            "criterion": data["structural_constraints"][0]["criterion"],
            "observed": f"1RM gain: S={100*s_1rm_gain:+.1f}% vs S+E={100*se_1rm_gain:+.1f}%; VO2max fold: E={e_vo2:.3f} vs S+E={se_vo2:.3f}",
            "passed": passed,
        }
    ]


def test_hickson_1980():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]" for x in recs if not x["passed"]]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)
