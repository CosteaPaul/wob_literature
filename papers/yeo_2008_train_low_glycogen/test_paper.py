"""Validation tests for Yeo et al. (2008, J Appl Physiol, PMID 18772325) Train-Low vs Train-High."""
from pathlib import Path
from typing import Any, Dict, List
import yaml

from wob_physio.training import TrainingProgram, simulate_training_program

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def _simulate_arm(arm_cfg: Dict[str, Any], cohort: str):
    clean_cfg = {k: v for k, v in arm_cfg.items() if k != "k_glyc_refill"}
    prog = TrainingProgram.from_dict(clean_cfg)
    k_refill = float(arm_cfg.get("k_glyc_refill", 0.72))
    return simulate_training_program(
        prog,
        cohort=cohort,
        initial_state={"k_glyc_refill": k_refill},
    )


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    cohort = data.get("cohort_baseline", {}).get("category", "trained")
    progs = data["training_programs"]

    res_hi = _simulate_arm(progs["train_high"], cohort)
    res_lo = _simulate_arm(progs["train_low"], cohort)

    hi_fold = float(res_hi["final_state"]["legs_Vv_mito"]) / float(res_hi["initial_state"]["legs_Vv_mito"])
    lo_fold = float(res_lo["final_state"]["legs_Vv_mito"]) / float(res_lo["initial_state"]["legs_Vv_mito"])
    ratio = lo_fold / max(1e-6, hi_fold)

    spec = data["parameters"]["low_over_high_mito_fold_ratio"]
    lo, hi = float(spec["confidence_interval"][0]), float(spec["confidence_interval"][1])
    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "param_key": "low_over_high_mito_fold_ratio",
            "model_param": spec["model_params"][0],
            "model_value": ratio,
            "unit": spec["unit"],
            "reported_value": spec["reported_value"],
            "reported_se": spec["reported_se"],
            "ci_min": lo,
            "ci_max": hi,
            "passed": lo <= ratio <= hi,
            "description": spec["description"],
        }
    ]


def run_structural_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    ratio = run_checks(r=r)[0]["model_value"]
    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": data["structural_constraints"][0]["id"],
            "rule": data["structural_constraints"][0]["rule"],
            "criterion": data["structural_constraints"][0]["criterion"],
            "observed": f"Train-Low / Train-High Vv_mito fold ratio = {ratio:.3f}",
            "passed": ratio > 1.0,
        }
    ]


def test_yeo_2008():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]" for x in recs if not x["passed"]]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)
