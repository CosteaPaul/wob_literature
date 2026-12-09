"""Validation tests for Jacobs & Lundby (2013, J Appl Physiol, PMID 23221957)."""
from pathlib import Path
from typing import Any, Dict, List
import yaml

from utils.training import COHORT_BASELINES, TrainingProgram, simulate_training_program

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def _baseline_states():
    prog = TrainingProgram.from_dict({
        "name": "Baseline Snapshot",
        "phases": [{"name": "Rest", "weeks": 0.1, "modality": "rest"}],
    })
    act = simulate_training_program(prog, cohort="recreationally_active")["initial_state"]
    eli = simulate_training_program(prog, cohort="elite")["initial_state"]
    return act, eli


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    act, eli = _baseline_states()

    observed_map = {
        "elite_over_active_vo2max_ratio": float(eli["VO2_max_scale"]) / float(act["VO2_max_scale"]),
        "elite_over_active_cs_content_ratio": float(COHORT_BASELINES["elite"]["V_mito"]) / float(COHORT_BASELINES["recreationally_active"]["V_mito"]),
        "elite_over_active_mito_quality_ratio": float(eli["legs_Q_mito"]) / float(act["legs_Q_mito"]),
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
    act, eli = _baseline_states()
    v_ratio = float(COHORT_BASELINES["elite"]["V_mito"]) / float(COHORT_BASELINES["recreationally_active"]["V_mito"])
    q_ratio = float(eli["legs_Q_mito"]) / float(act["legs_Q_mito"])
    passed = (v_ratio > 1.0) and (q_ratio > 1.0)
    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": data["structural_constraints"][0]["id"],
            "rule": data["structural_constraints"][0]["rule"],
            "criterion": data["structural_constraints"][0]["criterion"],
            "observed": f"Elite/Active V_mito={v_ratio:.3f}x, Q_mito={q_ratio:.3f}x",
            "passed": passed,
        }
    ]


def test_jacobs_2013():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]" for x in recs if not x["passed"]]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)
