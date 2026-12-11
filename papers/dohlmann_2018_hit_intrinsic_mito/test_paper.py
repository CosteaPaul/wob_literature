"""Validation tests for Dohlmann et al. (2018, Physiol Rep, PMID 30221839) 6-wk low-volume HIT."""
from pathlib import Path
from typing import Any, Dict, List
from scipy.stats import norm
import yaml

from wob_physio.training import (
    TrainingProgram,
    simulate_training_program,
    simulate_training_program_mc,
)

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
    fin = res["final_state"]

    observed_map = {
        "hit_6wk_vo2max_fold": float(fin["VO2_max_scale"]) / float(init["VO2_max_scale"]),
        "hit_6wk_muscle_respiration_fold": float(fin["legs_AeroCap"]) / float(init["legs_AeroCap"]),
        "hit_6wk_cs_activity_fold": float(fin["legs_Vv_mito"]) / float(init["legs_Vv_mito"]),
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
            "reported_se": spec.get("reported_se"),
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
    vv_f = float(fin["legs_Vv_mito"]) / float(init["legs_Vv_mito"])
    q = float(fin["legs_Q_mito"])
    passed = (q >= 0.95) and (vo2_f >= 1.02) and (cap_f >= 1.07) and (vv_f >= 1.05)
    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": data["structural_constraints"][0]["id"],
            "rule": data["structural_constraints"][0]["rule"],
            "criterion": data["structural_constraints"][0]["criterion"],
            "observed": f"VO2={vo2_f:.3f}x, AeroCap={cap_f:.3f}x, Vv_mito={vv_f:.3f}x, Q_mito={q:.3f}",
            "passed": passed,
        }
    ]


def run_distributional_checks(mc_samples: int = 100, seed: int = 42) -> Dict[str, Any]:
    """Check that the model's 95% Monte Carlo predictive interval contains the empirical
    population spread (mean +/- SD inferred from paired P and n) for VO2max and skeletal
    muscle CS activity (Vv_mito) fold changes.
    """
    data = load_numbers()
    cohort_cfg = data.get("cohort_baseline", {})
    cohort = cohort_cfg.get("category", "sedentary")
    prog = TrainingProgram.from_dict(data["training_program"])
    meas_cv = {"VO2_max_scale": 0.025, "legs_Vv_mito": 0.08}

    res = simulate_training_program_mc(
        prog,
        cohort=cohort,
        initial_state=cohort_cfg.get("overrides") or None,
        n_samples=mc_samples,
        seed=seed,
        measurement_cv_spec=meas_cv,
    )

    arm_stats: Dict[str, Dict[str, Any]] = {}
    all_ok = True
    for state_key, param_key in (
        ("VO2_max_scale", "hit_6wk_vo2max_fold"),
        ("legs_Vv_mito", "hit_6wk_cs_activity_fold"),
    ):
        ci = res["mc_fold_ci"][state_key]
        spec = data["parameters"][param_key]
        emp_mean = float(spec["reported_value"])
        emp_sd = float(spec["reported_sd"])
        contained_mass = float(
            norm.cdf(ci["ci95_hi"], loc=emp_mean, scale=emp_sd)
            - norm.cdf(ci["ci95_lo"], loc=emp_mean, scale=emp_sd)
        )
        ok = contained_mass >= 0.85
        all_ok = all_ok and ok
        arm_stats[param_key] = {
            "mc_mean": float(ci["mean"]),
            "mc_ci95_lo": float(ci["ci95_lo"]),
            "mc_ci95_hi": float(ci["ci95_hi"]),
            "emp_mean": emp_mean,
            "emp_sd": emp_sd,
            "contained_mass": contained_mass,
            "passed": ok,
        }

    return {
        "paper_id": data["paper_id"],
        "arms": arm_stats,
        "passed": all_ok,
    }


def test_dohlmann_2018():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]" for x in recs if not x["passed"]]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)
