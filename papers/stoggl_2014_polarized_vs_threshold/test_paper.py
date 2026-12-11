"""Self-contained validation tests for Stoggl & Sperlich (2014) Front Physiol 5:33.

Compares the four 9-week day-by-day endurance training concepts in well-trained
athletes (VO2peak = 62.6 +/- 7.1 mL/kg/min):
  - POL  (Polarized: ~68% LOW, 6% LT, 26% HIGH)
  - HIIT (Condensed HIIT blocks: 43% LOW, 57% HIGH)
  - THR  (Threshold: 46% LOW, 54% LT, 0% HIGH)
  - HVT  (High-Volume Low-Intensity: 83% LOW, 16% LT, 1% HIGH)
"""
from pathlib import Path
from typing import Any, Dict, List
from scipy.stats import norm
import yaml

from wob_physio.model import load_adaptation_model
from wob_physio.training import (
    TrainingPhase,
    TrainingProgram,
    simulate_training_program,
    simulate_training_program_mc,
)

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def _day(name: str, dur_min: float, intensity: float) -> TrainingPhase:
    if dur_min <= 0.0 or intensity <= 0.0:
        return TrainingPhase(
            name=name,
            weeks=1.0 / 7.0,
            modality="cycling",
            aerobic_sessions_per_week=0.0,
            aerobic_duration_min=0.0,
            aerobic_intensity=0.0,
        )
    return TrainingPhase(
        name=name,
        weeks=1.0 / 7.0,
        modality="cycling",
        aerobic_sessions_per_week=7.0,
        aerobic_duration_min=float(dur_min),
        aerobic_intensity=float(intensity),
        progressive_overload=True,
    )


def _build_stoggl_programs() -> Dict[str, TrainingProgram]:
    """Construct the exact 9-week (63-day) day-by-day protocols from Fig. 1 & Methods."""
    # Zone intensities matching Stoggl & Sperlich (2014) HR/lactate definitions:
    # LOW: <2 mmol/L (~68% VO2peak), LT: 3-5 mmol/L (~81% VO2peak),
    # HIGH: 4x4 min @ 90-95% HRpeak (~22 min effective high-intensity load @ 92% VO2peak)
    I_LOW, I_LT, I_HIGH = 0.68, 0.81, 0.92
    H_MIN = 22.0

    # 1. POL: 3 x (2 load wk + 1 recov wk)
    pol_load_wk = [
        _day("HIIT", H_MIN, I_HIGH),
        _day("LOW_long", 180, I_LOW),
        _day("LOW", 90, I_LOW),
        _day("REST", 0, 0),
        _day("HIIT", H_MIN, I_HIGH),
        _day("LOW_long", 180, I_LOW),
        _day("LOW", 90, I_LOW),
    ]
    pol_recov_wk = [
        _day("REST", 0, 0),
        _day("HIIT", H_MIN, I_HIGH),
        _day("REST", 0, 0),
        _day("LOW", 90, I_LOW),
        _day("REST", 0, 0),
        _day("LOW_long", 150, I_LOW),
        _day("REST", 0, 0),
    ]
    pol_days = (pol_load_wk * 2 + pol_recov_wk) * 3

    # 2. THR: 3 x (2 load wk + 1 recov wk)
    thr_load_wk = [
        _day("LT_60", 60, I_LT),
        _day("LOW", 90, I_LOW),
        _day("LT_90", 90, I_LT),
        _day("REST", 0, 0),
        _day("LT_60", 60, I_LT),
        _day("LT_fartlek", 75, I_LT),
        _day("LOW", 90, I_LOW),
    ]
    thr_recov_wk = [
        _day("REST", 0, 0),
        _day("LT_60", 60, I_LT),
        _day("REST", 0, 0),
        _day("LOW", 60, I_LOW),
        _day("REST", 0, 0),
        _day("LT_60", 60, I_LT),
        _day("REST", 0, 0),
    ]
    thr_days = (thr_load_wk * 2 + thr_recov_wk) * 3

    # 3. HIIT: 2 x (1 adapt wk + 16d condensed block [4 x (3 HIIT + 1 REST)] + 1 recov wk) + 3d
    hiit_adapt_wk = [
        _day("HIIT", H_MIN, I_HIGH),
        _day("LOW", 90, I_LOW),
        _day("LOW", 90, I_LOW),
        _day("REST", 0, 0),
        _day("HIIT", H_MIN, I_HIGH),
        _day("LOW_120", 120, I_LOW),
        _day("LOW", 90, I_LOW),
    ]
    hiit_block_16d = (
        [_day("HIIT", H_MIN, I_HIGH), _day("HIIT", H_MIN, I_HIGH), _day("HIIT", H_MIN, I_HIGH), _day("REST", 0, 0)] * 4
    )
    hiit_recov_wk = [
        _day("REST", 0, 0),
        _day("LOW", 90, I_LOW),
        _day("REST", 0, 0),
        _day("LOW", 90, I_LOW),
        _day("LOW", 90, I_LOW),
        _day("REST", 0, 0),
        _day("LOW", 90, I_LOW),
    ]
    hiit_days = (hiit_adapt_wk + hiit_block_16d + hiit_recov_wk) * 2 + [
        _day("LOW", 90, I_LOW),
        _day("REST", 0, 0),
        _day("LOW", 90, I_LOW),
    ]

    # 4. HVT: 3 x (2 load wk + 1 recov wk)
    hvt_load_wk = [
        _day("LOW", 90, I_LOW),
        _day("LOW_long", 180, I_LOW),
        _day("LOW", 90, I_LOW),
        _day("REST", 0, 0),
        _day("LT_60", 60, I_LT),
        _day("LOW_long", 180, I_LOW),
        _day("LOW", 90, I_LOW),
    ]
    hvt_recov_wk = [
        _day("REST", 0, 0),
        _day("LOW", 90, I_LOW),
        _day("REST", 0, 0),
        _day("LOW", 90, I_LOW),
        _day("REST", 0, 0),
        _day("LOW_long", 165, I_LOW),
        _day("REST", 0, 0),
    ]
    hvt_days = (hvt_load_wk * 2 + hvt_recov_wk) * 3

    return {
        "POL": TrainingProgram(name="Stoggl 2014 POL (9 wk)", phases=pol_days),
        "HIIT": TrainingProgram(name="Stoggl 2014 HIIT (9 wk)", phases=hiit_days),
        "THR": TrainingProgram(name="Stoggl 2014 THR (9 wk)", phases=thr_days),
        "HVT": TrainingProgram(name="Stoggl 2014 HVT (9 wk)", phases=hvt_days),
    }


def _simulate_all_arms(data: Dict[str, Any]) -> Dict[str, Dict[str, Any]]:
    cohort_cfg = data.get("cohort_baseline", {})
    cohort = cohort_cfg.get("category", "trained")
    overrides = cohort_cfg.get("overrides") or None
    r_adapt = load_adaptation_model()
    programs = _build_stoggl_programs()
    return {
        arm: simulate_training_program(
            prog,
            r_adapt=r_adapt,
            cohort=cohort,
            initial_state=overrides,
            steps_per_day=1,
        )
        for arm, prog in programs.items()
    }


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    sims = _simulate_all_arms(data)

    pol_vo2 = float(sims["POL"]["fold_changes"]["VO2_max_scale"])
    pol_vp4 = float(sims["POL"]["fold_changes"]["Maintained_Power_scale"])
    hiit_vo2 = float(sims["HIIT"]["fold_changes"]["VO2_max_scale"])
    hiit_vp4 = float(sims["HIIT"]["fold_changes"]["Maintained_Power_scale"])
    thr_vo2 = float(sims["THR"]["fold_changes"]["VO2_max_scale"])
    thr_vp4 = float(sims["THR"]["fold_changes"]["Maintained_Power_scale"])
    hvt_vo2 = float(sims["HVT"]["fold_changes"]["VO2_max_scale"])
    hvt_vp4 = float(sims["HVT"]["fold_changes"]["Maintained_Power_scale"])

    obs_map = {
        "pol_vo2peak_9wk_fold": pol_vo2,
        "pol_vp4_9wk_fold": pol_vp4,
        "hiit_vo2peak_9wk_fold": hiit_vo2,
        "hiit_vp4_9wk_fold": hiit_vp4,
        "thr_vo2peak_9wk_fold": thr_vo2,
        "thr_vp4_9wk_fold": thr_vp4,
        "hvt_vo2peak_9wk_fold": hvt_vo2,
        "hvt_vp4_9wk_fold": hvt_vp4,
        "pol_minus_thr_vo2peak_fold": pol_vo2 - thr_vo2,
        "pol_minus_hvt_vo2peak_fold": pol_vo2 - hvt_vo2,
        "pol_minus_thr_vp4_fold": pol_vp4 - thr_vp4,
        "pol_minus_hvt_vp4_fold": pol_vp4 - hvt_vp4,
    }

    results: List[Dict[str, Any]] = []
    for pkey, obs_val in obs_map.items():
        pspec = data["parameters"][pkey]
        plo, phi = float(pspec["confidence_interval"][0]), float(pspec["confidence_interval"][1])
        results.append({
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "param_key": pkey,
            "model_param": pspec["model_params"][0],
            "model_value": obs_val,
            "unit": pspec["unit"],
            "reported_value": pspec["reported_value"],
            "reported_se": pspec.get("reported_se"),
            "ci_min": plo,
            "ci_max": phi,
            "passed": plo <= obs_val <= phi,
            "description": pspec["description"],
        })
    return results


def run_structural_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    sims = _simulate_all_arms(data)

    vo2 = {arm: float(sims[arm]["fold_changes"]["VO2_max_scale"]) for arm in ("POL", "HIIT", "THR", "HVT")}
    vp4 = {arm: float(sims[arm]["fold_changes"]["Maintained_Power_scale"]) for arm in ("POL", "HIIT", "THR", "HVT")}

    passed = (
        vo2["POL"] > vo2["HIIT"]
        and vo2["POL"] > vo2["THR"]
        and vo2["POL"] > vo2["HVT"]
        and vp4["POL"] > vp4["THR"]
        and vp4["POL"] > vp4["HVT"]
    )
    detail = (
        f"VO2peak fold: POL={vo2['POL']:.3f}, HIIT={vo2['HIIT']:.3f}, THR={vo2['THR']:.3f}, HVT={vo2['HVT']:.3f} | "
        f"V/P4 fold: POL={vp4['POL']:.3f}, HIIT={vp4['HIIT']:.3f}, THR={vp4['THR']:.3f}, HVT={vp4['HVT']:.3f}"
    )
    sc = data["structural_constraints"][0]
    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": sc["id"],
            "rule": sc["rule"],
            "criterion": sc["criterion"],
            "observed": detail,
            "passed": passed,
        }
    ]


def run_distributional_checks(mc_samples: int = 100, seed: int = 42) -> Dict[str, Any]:
    """Check that the model's 95% Monte Carlo predictive interval contains the empirical
    population spread (mean +/- SD) reported across POL, HIIT, THR, and HVT for VO2peak and V/P4.
    """
    data = load_numbers()
    cohort_cfg = data.get("cohort_baseline", {})
    cohort = cohort_cfg.get("category", "trained")
    overrides = cohort_cfg.get("overrides") or None
    programs = _build_stoggl_programs()
    meas_cv = {"VO2_max_scale": 0.025, "Maintained_Power_scale": 0.025}

    arm_specs = (
        ("POL", "pol_vo2peak_9wk_fold", "pol_vp4_9wk_fold", seed),
        ("HIIT", "hiit_vo2peak_9wk_fold", "hiit_vp4_9wk_fold", seed + 1),
        ("THR", "thr_vo2peak_9wk_fold", "thr_vp4_9wk_fold", seed + 2),
        ("HVT", "hvt_vo2peak_9wk_fold", "hvt_vp4_9wk_fold", seed + 3),
    )

    arm_stats: Dict[str, Dict[str, Any]] = {}
    all_ok = True
    for arm_name, vo2_key, vp4_key, arm_seed in arm_specs:
        res = simulate_training_program_mc(
            programs[arm_name],
            cohort=cohort,
            initial_state=overrides,
            steps_per_day=1,
            n_samples=mc_samples,
            seed=arm_seed,
            measurement_cv_spec=meas_cv,
        )
        for var_name, param_key, label in (
            ("VO2_max_scale", vo2_key, f"{arm_name.lower()}_vo2peak"),
            ("Maintained_Power_scale", vp4_key, f"{arm_name.lower()}_vp4"),
        ):
            ci = res["mc_fold_ci"][var_name]
            spec = data["parameters"][param_key]
            emp_mean = float(spec["reported_value"])
            emp_sd = float(spec["reported_sd"])
            contained_mass = float(
                norm.cdf(ci["ci95_hi"], loc=emp_mean, scale=emp_sd)
                - norm.cdf(ci["ci95_lo"], loc=emp_mean, scale=emp_sd)
            )
            arm_ok = contained_mass >= 0.85
            all_ok = all_ok and arm_ok
            arm_stats[label] = {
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


def test_stoggl_2014_polarized_vs_threshold():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [
        f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]"
        for x in recs
        if not x["passed"]
    ]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)
