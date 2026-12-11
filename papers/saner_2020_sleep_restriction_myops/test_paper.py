"""Validation tests for Saner et al. (2020, J Physiol, PMC7217042) sleep restriction & MyoPS.

Tests whether the adaptation model captures the absolute 5-day myofibrillar protein
synthesis fractional synthetic rates (MyoPS FSR, %/day) across NS (1.53 +/- 0.09),
SR (1.24 +/- 0.21), and SR+EX (1.61 +/- 0.14), as well as the randomized contrasts
(SR - NS = -0.29 %/day, SR+EX - SR = +0.37 %/day, SR+EX - NS = +0.08 %/day).
"""
from pathlib import Path
from typing import Any, Dict, List
from scipy.stats import norm
import yaml

from wob_physio.model import load_adaptation_model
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
    r_adapt = load_adaptation_model()
    available = set(r_adapt.getGlobalParameterIds()) | set(r_adapt.getFloatingSpeciesIds())
    assert "MyoPS_fsr" in available, (
        "Model does not expose the integrated myofibrillar protein synthesis rate (MyoPS_fsr, %/day)"
    )

    results = [
        simulate_training_program(
            TrainingProgram.from_dict(progs[name]),
            r_adapt=r_adapt,
            cohort=cohort,
            tracked_keys=("MyoPS_fsr",),
        )
        for name in ("NS_8h", "SR_4h", "SR_EX_4h_HIIE")
    ]

    st_ns, st_sr, st_srex = (res["final_state"] for res in results)
    ns_val = float(st_ns["MyoPS_fsr"])
    sr_val = float(st_sr["MyoPS_fsr"])
    srex_val = float(st_srex["MyoPS_fsr"])
    assert ns_val > 0, "Normal-sleep MyoPS FSR must be positive"

    observed_map = {
        "ns_myops_fsr": ns_val,
        "sr_myops_fsr": sr_val,
        "sr_ex_myops_fsr": srex_val,
        "sr_minus_ns_myops_fsr": sr_val - ns_val,
        "sr_ex_minus_sr_myops_fsr": srex_val - sr_val,
        "sr_ex_minus_ns_myops_fsr": srex_val - ns_val,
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
    sr_vs_ns = recs["sr_minus_ns_myops_fsr"]
    srex_vs_sr = recs["sr_ex_minus_sr_myops_fsr"]
    srex_vs_ns = recs["sr_ex_minus_ns_myops_fsr"]
    passed = (sr_vs_ns <= -0.132) and (srex_vs_sr >= 0.195) and (-0.035 <= srex_vs_ns <= 0.195)
    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": data["structural_constraints"][0]["id"],
            "rule": data["structural_constraints"][0]["rule"],
            "criterion": data["structural_constraints"][0]["criterion"],
            "observed": (
                f"dMyoPS (%/day): SR-NS={sr_vs_ns:+.3f}, "
                f"SR+EX-SR={srex_vs_sr:+.3f}, SR+EX-NS={srex_vs_ns:+.3f}"
            ),
            "passed": passed,
        }
    ]


def run_distributional_checks(mc_samples: int = 100, seed: int = 42) -> Dict[str, Any]:
    """Check that the model's 95% MC predictive interval covers the empirical MyoPS FSR spread."""
    data = load_numbers()
    cohort = data.get("cohort_baseline", {}).get("category", "recreationally_active")
    progs = data["training_programs"]
    r_adapt = load_adaptation_model()
    available = set(r_adapt.getGlobalParameterIds()) | set(r_adapt.getFloatingSpeciesIds())
    assert "MyoPS_fsr" in available, (
        "Model does not expose the integrated myofibrillar protein synthesis rate (MyoPS_fsr, %/day)"
    )

    arm_stats: Dict[str, Dict[str, float]] = {}
    all_ok = True
    for arm_key, param_key, arm_seed in (
        ("NS_8h", "ns_myops_fsr", seed),
        ("SR_4h", "sr_myops_fsr", seed + 1),
        ("SR_EX_4h_HIIE", "sr_ex_myops_fsr", seed + 2),
    ):
        prog = TrainingProgram.from_dict(progs[arm_key])
        res = simulate_training_program_mc(
            prog,
            cohort=cohort,
            n_samples=mc_samples,
            seed=arm_seed,
            tracked_keys=("MyoPS_fsr",),
        )
        ci = res["mc_final_ci"]["MyoPS_fsr"]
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


def test_saner_2020():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [
        f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]"
        for x in recs if not x["passed"]
    ]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)


def test_sleep_opportunity_reaches_model():
    progs = load_numbers()["training_programs"]
    assert _simulate_group(progs["NS_8h"], "recreationally_active")["final_state"]["sleep_opportunity_h"] == 8.0
    assert _simulate_group(progs["SR_4h"], "recreationally_active")["final_state"]["sleep_opportunity_h"] == 4.0
