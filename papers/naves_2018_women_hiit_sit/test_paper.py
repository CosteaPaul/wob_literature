"""Validation tests for Naves et al. (2018, Front Physiol, DOI 10.3389/fphys.2018.01738)."""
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
    return simulate_training_program(prog, cohort=cohort, initial_state=overrides)


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    cb = data.get("cohort_baseline", {})
    cohort = cb.get("category", "recreationally_active")
    overrides = cb.get("overrides") or {}
    progs = data["training_programs"]

    res_hiit = _simulate_arm(progs["hiit"], cohort, overrides)
    res_sit = _simulate_arm(progs["sit"], cohort, overrides)

    hiit_vo2 = float(res_hiit["final_state"]["VO2_max_scale"]) / float(res_hiit["initial_state"]["VO2_max_scale"])
    sit_vo2 = float(res_sit["final_state"]["VO2_max_scale"]) / float(res_sit["initial_state"]["VO2_max_scale"])

    observed_map = {
        "hiit_vo2peak_fold": hiit_vo2,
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
    hiit_v = recs["hiit_vo2peak_fold"]
    sit_v = recs["sit_vo2peak_fold"]
    passed = (hiit_v > 1.04) and (sit_v > 1.04) and (abs(sit_v - hiit_v) < 0.08)
    sc = data["structural_constraints"][0]
    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": sc["id"],
            "rule": sc["rule"],
            "criterion": sc["criterion"],
            "observed": f"HIIT={hiit_v:.4f}, SIT={sit_v:.4f}",
            "passed": passed,
        }
    ]


def test_naves_2018_women_hiit_sit():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]" for x in recs if not x["passed"]]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)
