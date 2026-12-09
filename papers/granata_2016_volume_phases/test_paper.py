"""Self-contained 3-phase volume overload and taper reversal tests for Granata et al. (2016)."""
from pathlib import Path
from typing import Any, Dict, List
import yaml

from utils.training import TrainingProgram, simulate_training_program

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def run_checks(r=None) -> List[Dict[str, Any]]:
    """Validate Granata et al. (2016) NVT -> HVT -> RVT mitochondrial trajectory."""
    data = load_numbers()
    cohort_cfg = data.get("cohort_baseline", {})
    prog = TrainingProgram.from_dict(data["training_program"])
    res = simulate_training_program(
        prog,
        cohort=cohort_cfg.get("category", "recreationally_active"),
        initial_state=cohort_cfg.get("overrides") or None,
    )
    init_vv = float(res["initial_state"]["legs_Vv_mito"])
    snap_nvt, snap_hvt, snap_rvt = res["phase_snapshots"]

    observed_map = {
        "hvt_20d_vl_mito_fold": float(snap_hvt["legs_Vv_mito"]) / init_vv,
        "rvt_2wk_taper_vl_mito_fold": float(snap_rvt["legs_Vv_mito"]) / init_vv,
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
        cohort=cohort_cfg.get("category", "recreationally_active"),
        initial_state=cohort_cfg.get("overrides") or None,
    )
    init_vv = float(res["initial_state"]["legs_Vv_mito"])
    snap_nvt, snap_hvt, snap_rvt = res["phase_snapshots"]
    nvt_f = float(snap_nvt["legs_Vv_mito"]) / init_vv
    hvt_f = float(snap_hvt["legs_Vv_mito"]) / init_vv
    rvt_f = float(snap_rvt["legs_Vv_mito"]) / init_vv
    passed = (hvt_f >= 1.35) and (hvt_f > nvt_f + 0.15) and (rvt_f < hvt_f - 0.12)
    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": data["structural_constraints"][0]["id"],
            "rule": data["structural_constraints"][0]["rule"],
            "criterion": data["structural_constraints"][0]["criterion"],
            "observed": f"NVT={nvt_f:.3f}x -> HVT={hvt_f:.3f}x -> RVT={rvt_f:.3f}x",
            "passed": passed,
        }
    ]


def test_granata_2016():
    run_checks()
    run_structural_checks()
