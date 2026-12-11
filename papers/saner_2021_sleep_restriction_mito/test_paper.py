"""Validation tests for Saner et al. (2021, Mol Metab, PMC7704425) sleep restriction & mitochondria.

Tests whether the adaptation model captures the post/pre fold changes in intrinsic
mitochondrial respiratory function (ETF+CI+CII)P across NS (0.900), SR (0.820; -18%,
P = 0.001), and SR+EX (0.991; P = 0.997), as well as the randomized contrasts
(SR - NS = -0.080, SR+EX - SR = +0.171, P = 0.029).
"""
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


def _simulate_group(group_cfg: Dict[str, Any], cohort: str):
    prog = TrainingProgram.from_dict(group_cfg)
    return simulate_training_program(prog, cohort=cohort)


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    cohort = data.get("cohort_baseline", {}).get("category", "recreationally_active")
    progs = data["training_programs"]

    res_ns = _simulate_group(progs["NS_8h"], cohort)
    res_sr = _simulate_group(progs["SR_4h"], cohort)
    res_srex = _simulate_group(progs["SR_EX_4h_HIIE"], cohort)

    ns_q_fold = float(res_ns["final_state"]["legs_Q_mito"]) / max(1e-6, float(res_ns["initial_state"]["legs_Q_mito"]))
    sr_q_fold = float(res_sr["final_state"]["legs_Q_mito"]) / max(1e-6, float(res_sr["initial_state"]["legs_Q_mito"]))
    srex_q_fold = float(res_srex["final_state"]["legs_Q_mito"]) / max(1e-6, float(res_srex["initial_state"]["legs_Q_mito"]))

    observed_map = {
        "ns_5d_mito_respiration_fold": ns_q_fold,
        "sr_5d_mito_respiration_fold": sr_q_fold,
        "sr_ex_5d_mito_respiration_fold": srex_q_fold,
        "sr_minus_ns_mito_respiration_fold": sr_q_fold - ns_q_fold,
        "sr_ex_minus_sr_mito_respiration_fold": srex_q_fold - sr_q_fold,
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
    ns_f = recs["ns_5d_mito_respiration_fold"]
    sr_f = recs["sr_5d_mito_respiration_fold"]
    srex_f = recs["sr_ex_5d_mito_respiration_fold"]
    diff_srex_sr = recs["sr_ex_minus_sr_mito_respiration_fold"]
    passed = (sr_f < 0.92) and (diff_srex_sr >= 0.031)
    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": data["structural_constraints"][0]["id"],
            "rule": data["structural_constraints"][0]["rule"],
            "criterion": data["structural_constraints"][0]["criterion"],
            "observed": (
                f"legs_Q_mito fold: NS={ns_f:.3f}, SR={sr_f:.3f}, "
                f"SR+EX={srex_f:.3f}, SR+EX-SR={diff_srex_sr:+.3f}"
            ),
            "passed": passed,
        }
    ]


def run_distributional_checks(mc_samples: int = 100, seed: int = 42) -> Dict[str, Any]:
    """Check that the model's 95% MC predictive interval covers the empirical population
    spread (mean +/- SD) of (ETF+CI+CII)P respiration fold changes across NS, SR, and SR+EX,
    incorporating the paper's reported respirometry assay CV of 12%.
    """
    data = load_numbers()
    cohort = data.get("cohort_baseline", {}).get("category", "recreationally_active")
    progs = data["training_programs"]
    meas_cv = {"legs_Q_mito": 0.12}

    arm_stats: Dict[str, Dict[str, float]] = {}
    all_ok = True
    for arm_key, param_key, arm_seed in (
        ("NS_8h", "ns_5d_mito_respiration_fold", seed),
        ("SR_4h", "sr_5d_mito_respiration_fold", seed + 1),
        ("SR_EX_4h_HIIE", "sr_ex_5d_mito_respiration_fold", seed + 2),
    ):
        prog = TrainingProgram.from_dict(progs[arm_key])
        res = simulate_training_program_mc(
            prog,
            cohort=cohort,
            n_samples=mc_samples,
            seed=arm_seed,
            measurement_cv_spec=meas_cv,
        )
        ci = res["mc_fold_ci"]["legs_Q_mito"]
        spec = data["parameters"][param_key]
        emp_mean = float(spec["reported_value"])
        emp_sd = float(spec["reported_sd"])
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


def test_saner_2021():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]" for x in recs if not x["passed"]]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)


def test_sleep_opportunity_reaches_model():
    progs = load_numbers()["training_programs"]
    assert _simulate_group(progs["NS_8h"], "recreationally_active")["final_state"]["sleep_opportunity_h"] == 8.0
    assert _simulate_group(progs["SR_4h"], "recreationally_active")["final_state"]["sleep_opportunity_h"] == 4.0
