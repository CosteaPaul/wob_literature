"""Validation tests for Bonafiglia et al. (2016, PLOS ONE, DOI 10.1371/journal.pone.0167790)."""
from pathlib import Path
from typing import Any, Dict, List
import yaml

from wob_physio.training import TrainingProgram, simulate_training_program

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def _simulate_arm(arm_cfg: Dict[str, Any], cohort: str, overrides: Dict[str, Any]):
    prog = TrainingProgram.from_dict(arm_cfg)
    return simulate_training_program(prog, cohort=cohort, initial_state=overrides or None)


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    cb = data.get("cohort_baseline", {})
    cohort = cb.get("category", "recreationally_active")
    overrides = cb.get("overrides") or {}
    progs = data["training_programs"]

    res_end = _simulate_arm(progs["end"], cohort, overrides)
    res_sit = _simulate_arm(progs["sit"], cohort, overrides)

    end_vo2 = float(res_end["final_state"]["VO2_max_scale"]) / float(res_end["initial_state"]["VO2_max_scale"])
    sit_vo2 = float(res_sit["final_state"]["VO2_max_scale"]) / float(res_sit["initial_state"]["VO2_max_scale"])

    observed_map = {
        "end_vo2peak_fold": end_vo2,
        "sit_vo2peak_fold": sit_vo2,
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
    end_v = recs["end_vo2peak_fold"]
    sit_v = recs["sit_vo2peak_fold"]
    passed = (end_v > 1.00) and (sit_v > 1.00) and (abs(end_v - sit_v) < 0.05)
    sc = data["structural_constraints"][0]
    return [{
        "paper_id": data["paper_id"],
        "doi": data["doi"],
        "human_verified": bool(data["human_verified"]),
        "constraint_id": sc["id"],
        "rule": sc["rule"],
        "criterion": sc["criterion"],
        "observed": f"3-wk END VO2={end_v:.3f}x, SIT VO2={sit_v:.3f}x",
        "passed": passed,
    }]


def test_bonafiglia_2016_end_sit_crossover():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]" for x in recs if not x["passed"]]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)
