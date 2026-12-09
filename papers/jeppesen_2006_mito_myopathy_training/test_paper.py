"""Validation tests for Jeppesen et al. (2006, Brain, PMID 16815877) 12-wk cycling + 8-wk deconditioning."""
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
        cohort=cohort_cfg.get("category", "sedentary"),
        initial_state=cohort_cfg.get("overrides") or None,
    )


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    res = _simulate(data)
    init = res["initial_state"]
    snap_12wk, snap_dec = res["phase_snapshots"]

    observed_map = {
        "healthy_12wk_vo2max_fold": float(snap_12wk["VO2_max_scale"]) / float(init["VO2_max_scale"]),
        "healthy_12wk_cs_mito_fold": float(snap_12wk["legs_Vv_mito"]) / float(init["legs_Vv_mito"]),
        "decond_8wk_cs_return_fold": float(snap_dec["legs_Vv_mito"]) / float(init["legs_Vv_mito"]),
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
    snap_12wk, snap_dec = res["phase_snapshots"]
    vv_12 = float(snap_12wk["legs_Vv_mito"]) / float(init["legs_Vv_mito"])
    vv_dec = float(snap_dec["legs_Vv_mito"]) / float(init["legs_Vv_mito"])
    q_12 = float(snap_12wk["legs_Q_mito"])
    passed = (q_12 >= 0.98) and (vv_12 > 1.30) and (vv_dec < vv_12 - 0.25)
    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": data["structural_constraints"][0]["id"],
            "rule": data["structural_constraints"][0]["rule"],
            "criterion": data["structural_constraints"][0]["criterion"],
            "observed": f"Q_mito_12wk={q_12:.3f}, Vv_12wk={vv_12:.3f}x -> Decond_8wk={vv_dec:.3f}x",
            "passed": passed,
        }
    ]


def test_jeppesen_2006():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]" for x in recs if not x["passed"]]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)
