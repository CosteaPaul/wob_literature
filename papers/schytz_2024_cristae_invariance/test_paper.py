"""Self-contained human cross-cohort mitochondrial hierarchy & elite saturation tests for Schytz et al. (2024)."""
from pathlib import Path
from typing import Any, Dict, List
import yaml

from utils.training import COHORT_BASELINES, TrainingProgram, simulate_training_program

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def run_checks(r=None) -> List[Dict[str, Any]]:
    """Validate Schytz et al. (2024) human cohort mitochondrial hierarchy (UT < RA < Trained < Elite)."""
    data = load_numbers()

    observed_map = {
        "recreationally_active_vs_untrained_mito_fold": float(COHORT_BASELINES["recreationally_active"]["V_mito"]),
        "trained_vs_untrained_mito_fold": float(COHORT_BASELINES["trained"]["V_mito"]),
        "elite_xc_vs_untrained_mito_fold": float(COHORT_BASELINES["elite"]["V_mito"]),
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
    ut = float(COHORT_BASELINES["untrained"]["V_mito"])
    ra = float(COHORT_BASELINES["recreationally_active"]["V_mito"])
    tr = float(COHORT_BASELINES["trained"]["V_mito"])
    el = float(COHORT_BASELINES["elite"]["V_mito"])

    prog = TrainingProgram.from_dict(data["training_program"])
    ut_fold = float(simulate_training_program(prog, cohort="untrained")["fold_changes"]["legs_Vv_mito"])
    el_fold = float(simulate_training_program(prog, cohort="elite")["fold_changes"]["legs_Vv_mito"])

    passed = (ut < ra < tr < el) and (el_fold <= 1.00) and (ut_fold >= 1.35)
    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": data["structural_constraints"][0]["id"],
            "rule": data["structural_constraints"][0]["rule"],
            "criterion": data["structural_constraints"][0]["criterion"],
            "observed": f"Hierarchy {ut:.2f} < {ra:.2f} < {tr:.2f} < {el:.2f}; 6-wk Hoppeler gain: UT={ut_fold:.3f}x (+{(ut_fold-1)*100:.1f}%), Elite={el_fold:.3f}x ({(el_fold-1)*100:+.1f}%)",
            "passed": passed,
        }
    ]


def test_schytz_2024():
    run_checks()
    run_structural_checks()
