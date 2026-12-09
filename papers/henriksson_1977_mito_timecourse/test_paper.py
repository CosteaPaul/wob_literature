"""Self-contained training & detraining time-course tests for Henriksson & Reitman (1977)."""
from pathlib import Path
from typing import Any, Dict, List
import yaml

from utils.training import TrainingProgram, simulate_training_program

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def run_checks(r=None) -> List[Dict[str, Any]]:
    """Validate Henriksson & Reitman (1977) 8-wk training + 6-wk detraining time course."""
    data = load_numbers()
    cohort_cfg = data.get("cohort_baseline", {})
    prog = TrainingProgram.from_dict(data["training_program"])
    res = simulate_training_program(
        prog,
        cohort=cohort_cfg.get("category", "untrained"),
        initial_state=cohort_cfg.get("overrides") or None,
    )
    init = res["initial_state"]
    snap_train = res["phase_snapshots"][0]
    snap_detrain = res["phase_snapshots"][1]

    observed_map = {
        "vl_oxidative_capacity_8wk_fold": float(snap_train["legs_Vv_mito"]) / float(init["legs_Vv_mito"]),
        "vo2max_8wk_fold": float(snap_train["VO2_max_scale"]) / float(init["VO2_max_scale"]),
        "vl_oxidative_capacity_6wk_detrain_fold": float(snap_detrain["legs_Vv_mito"]) / float(init["legs_Vv_mito"]),
        "vo2max_6wk_detrain_fold": float(snap_detrain["VO2_max_scale"]) / float(init["VO2_max_scale"]),
    }

    records: List[Dict[str, Any]] = []
    for pkey, obs_val in observed_map.items():
        spec = data["parameters"][pkey]
        lo, hi = float(spec["confidence_interval"][0]), float(spec["confidence_interval"][1])
        assert lo <= obs_val <= hi, f"{pkey}={obs_val:.4f} outside [{lo}, {hi}]"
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
            "passed": True,
            "description": spec["description"],
        })

    return records


def run_structural_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    cohort_cfg = data.get("cohort_baseline", {})
    prog = TrainingProgram.from_dict(data["training_program"])
    res = simulate_training_program(
        prog,
        cohort=cohort_cfg.get("category", "untrained"),
        initial_state=cohort_cfg.get("overrides") or None,
    )
    snap_detrain = res["phase_snapshots"][1]
    vv_det = float(snap_detrain["legs_Vv_mito"])
    vo2_det = float(snap_detrain["VO2_max_scale"])
    passed = (vv_det <= 1.08) and (vo2_det >= 1.10)
    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": data["structural_constraints"][0]["id"],
            "rule": data["structural_constraints"][0]["rule"],
            "criterion": data["structural_constraints"][0]["criterion"],
            "observed": f"After 6 wk detrain: legs_Vv_mito={vv_det:.3f}x, VO2_max={vo2_det:.3f}x",
            "passed": passed,
        }
    ]


def test_henriksson_1977():
    run_checks()
    run_structural_checks()
