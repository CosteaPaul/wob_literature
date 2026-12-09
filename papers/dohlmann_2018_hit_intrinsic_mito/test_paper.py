"""Validation tests for Dohlmann et al. (2018, Physiol Rep, PMID 30221839) 6-wk low-volume HIT."""
from pathlib import Path
from typing import Any, Dict, List
import yaml

from utils.training import TrainingProgram, simulate_training_program

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def _simulate(data: Dict[str, Any]):
    cohort_cfg = data.get("cohort_baseline", {})
    prog = TrainingProgram.from_dict(data["training_program"])
    return simulate_training_program(
        prog,
        cohort=cohort_cfg.get("category", "untrained"),
        initial_state=cohort_cfg.get("overrides") or None,
    )


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    res = _simulate(data)
    init = res["initial_state"]
    fin = res["final_state"]

    observed_map = {
        "hit_6wk_vo2max_fold": float(fin["VO2_max_scale"]) / float(init["VO2_max_scale"]),
        "hit_6wk_muscle_respiration_fold": float(fin["legs_AeroCap"]) / float(init["legs_AeroCap"]),
        "hit_6wk_intrinsic_mito_quality": float(fin["legs_Q_mito"]),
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
    res = _simulate(data)
    init = res["initial_state"]
    fin = res["final_state"]
    vo2_f = float(fin["VO2_max_scale"]) / float(init["VO2_max_scale"])
    cap_f = float(fin["legs_AeroCap"]) / float(init["legs_AeroCap"])
    q = float(fin["legs_Q_mito"])
    passed = (q >= 0.95) and (vo2_f >= 1.02) and (cap_f >= 1.07)
    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": data["structural_constraints"][0]["id"],
            "rule": data["structural_constraints"][0]["rule"],
            "criterion": data["structural_constraints"][0]["criterion"],
            "observed": f"VO2={vo2_f:.3f}x, AeroCap={cap_f:.3f}x, Q_mito={q:.3f}",
            "passed": passed,
        }
    ]


def test_dohlmann_2018():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]" for x in recs if not x["passed"]]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)
