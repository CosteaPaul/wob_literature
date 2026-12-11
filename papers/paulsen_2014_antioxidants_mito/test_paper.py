"""Validation tests for Paulsen et al. (2014, J Physiol, PMID 24492839) Vit C+E vs endurance."""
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


def _simulate_arm(arm_cfg: Dict[str, Any], cohort: str):
    prog = TrainingProgram.from_dict(arm_cfg)
    return simulate_training_program(prog, cohort=cohort)


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    cohort = data.get("cohort_baseline", {}).get("category", "recreationally_active")
    progs = data["training_programs"]

    res_pl = _simulate_arm(progs["placebo"], cohort)
    res_ce = _simulate_arm(progs["vit_ce"], cohort)

    pl_vo2 = float(res_pl["final_state"]["VO2_max_scale"]) / float(res_pl["initial_state"]["VO2_max_scale"])
    ce_vo2 = float(res_ce["final_state"]["VO2_max_scale"]) / float(res_ce["initial_state"]["VO2_max_scale"])
    pl_mito = float(res_pl["final_state"]["legs_Vv_mito"]) / float(res_pl["initial_state"]["legs_Vv_mito"])
    ce_mito = float(res_ce["final_state"]["legs_Vv_mito"]) / float(res_ce["initial_state"]["legs_Vv_mito"])

    observed_map = {
        "placebo_vo2max_fold": pl_vo2,
        "vit_ce_vo2max_fold": ce_vo2,
        "vit_ce_minus_placebo_vo2max_fold": ce_vo2 - pl_vo2,
        "placebo_cox4_fold": pl_mito,
        "vit_ce_cox4_fold": ce_mito,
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
    pl_mito_gain = recs["placebo_cox4_fold"] - 1.0
    ce_mito_gain = recs["vit_ce_cox4_fold"] - 1.0
    gain_ratio = ce_mito_gain / max(1e-6, pl_mito_gain)
    vo2_diff = abs(recs["vit_ce_minus_placebo_vo2max_fold"])
    passed = (pl_mito_gain > 0.0) and (gain_ratio < 0.55) and (vo2_diff < 0.027)
    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": data["structural_constraints"][0]["id"],
            "rule": data["structural_constraints"][0]["rule"],
            "criterion": data["structural_constraints"][0]["criterion"],
            "observed": f"VitC+E/Placebo Vv_mito gain ratio={gain_ratio:.3f}, |dVO2|={vo2_diff:.4f}",
            "passed": passed,
        }
    ]


def run_distributional_checks(mc_samples: int = 100, seed: int = 42) -> Dict[str, Any]:
    """Check that the model's 95% Monte Carlo predictive interval contains the empirical
    population spread (mean +/- SD) reported for both Placebo and Vit C+E VO2max fold changes.
    """
    data = load_numbers()
    cohort = data.get("cohort_baseline", {}).get("category", "recreationally_active")
    progs = data["training_programs"]
    meas_cv = {"VO2_max_scale": 0.025}

    arm_stats: Dict[str, Dict[str, float]] = {}
    all_ok = True
    for arm_key, param_key, arm_seed in (
        ("placebo", "placebo_vo2max_fold", seed),
        ("vit_ce", "vit_ce_vo2max_fold", seed + 1),
    ):
        prog = TrainingProgram.from_dict(progs[arm_key])
        res = simulate_training_program_mc(
            prog,
            cohort=cohort,
            n_samples=mc_samples,
            seed=arm_seed,
            measurement_cv_spec=meas_cv,
        )
        ci = res["mc_fold_ci"]["VO2_max_scale"]
        spec = data["parameters"][param_key]
        emp_mean = float(spec["reported_value"])
        emp_sd = float(spec["reported_sd"])
        # Fraction of the empirical population N(emp_mean, emp_sd^2) contained in model's 95% PI
        contained_mass = float(
            norm.cdf(ci["ci95_hi"], loc=emp_mean, scale=emp_sd)
            - norm.cdf(ci["ci95_lo"], loc=emp_mean, scale=emp_sd)
        )
        arm_ok = contained_mass >= 0.85
        all_ok = all_ok and arm_ok
        arm_stats[arm_key] = {
            "mc_mean": float(ci["mean"]),
            "mc_ci95_lo": float(ci["ci95_lo"]),
            "mc_ci95_hi": float(ci["ci95_hi"]),
            "emp_mean": emp_mean,
            "emp_sd": emp_sd,
            "contained_mass": contained_mass,
            "passed": arm_ok,
        }

    return {
        "paper_id": data["paper_id"],
        "arms": arm_stats,
        "passed": all_ok,
    }


def test_paulsen_2014():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]" for x in recs if not x["passed"]]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)
