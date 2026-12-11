"""Self-contained validation tests for Filipas et al. (2022) Scand J Med Sci Sports 32:498-511.

Compares four 16-week, TRIMP-matched training intensity distributions in well-trained male
endurance runners (n = 60 analysed, baseline VO2peak = 68 +/- 4 mL/kg/min):
  - PYR      (16 wk pyramidal: ~78% Z1, ~15% Z2, ~7% Z3)
  - POL      (16 wk polarized: ~80% Z1, ~6% Z2, ~14% Z3)
  - PYR->POL (8 wk pyramidal base -> 8 wk polarized sharpening; Lydiard-style progression)
  - POL->PYR (8 wk polarized -> 8 wk pyramidal; reverse progression)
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


def _build_mesocycle(kind: str) -> List[TrainingPhase]:
    """Exact 8-week (56-day) day-by-day mesocycle from Filipas et al. (2022) Table 1."""
    # Individualized ventilatory-threshold zones:
    # Z1 < VT1 (~68% VO2peak), Z2 VT1-VT2 (~81% VO2peak), Z3 > VT2 (~92% VO2peak)
    I_Z1, I_Z2, I_Z3 = 0.68, 0.81, 0.92

    wk8 = [
        _day("Mon_Z1", 50, I_Z1),
        _day("Tue_Z1", 40, I_Z1),
        _day("Wed_Test1", 20, I_Z3),
        _day("Thu_Z1", 30, I_Z1),
        _day("Fri_Test2", 17, I_Z3),
        _day("Sat_Rest", 0, 0),
        _day("Sun_Z1", 50, I_Z1),
    ]

    if kind == "PYR":
        def load_wk(z2_tue: float, z3_fri: float) -> List[TrainingPhase]:
            return [
                _day("Mon_Z1", 70, I_Z1),
                _day("Tue_Z2", z2_tue, I_Z2),
                _day("Wed_Z1", 70, I_Z1),
                _day("Thu_Z1", 60, I_Z1),
                _day("Fri_Z3", z3_fri, I_Z3),
                _day("Sat_Rest", 0, 0),
                _day("Sun_Z1", 60, I_Z1),
            ]

        wk4 = [
            _day("Mon_Z1", 50, I_Z1),
            _day("Tue_Z1", 40, I_Z1),
            _day("Wed_Z2", 40, I_Z2),
            _day("Thu_Z1", 30, I_Z1),
            _day("Fri_Z3", 20, I_Z3),
            _day("Sat_Rest", 0, 0),
            _day("Sun_Z1", 50, I_Z1),
        ]
        return (
            load_wk(55, 24)
            + load_wk(50, 28)
            + load_wk(55, 24)
            + wk4
            + load_wk(55, 24)
            + load_wk(50, 28)
            + load_wk(55, 24)
            + wk8
        )

    if kind == "POL":
        def load_wk(z3_tue: float, z3_fri: float) -> List[TrainingPhase]:
            return [
                _day("Mon_Z1", 70, I_Z1),
                _day("Tue_Z3", z3_tue, I_Z3),
                _day("Wed_Z1", 70, I_Z1),
                _day("Thu_Z1", 60, I_Z1),
                _day("Fri_Z3", z3_fri, I_Z3),
                _day("Sat_Rest", 0, 0),
                _day("Sun_Z1", 60, I_Z1),
            ]

        wk4 = [
            _day("Mon_Z1", 50, I_Z1),
            _day("Tue_Z1", 40, I_Z1),
            _day("Wed_Z3", 20, I_Z3),
            _day("Thu_Z1", 30, I_Z1),
            _day("Fri_Z3", 20, I_Z3),
            _day("Sat_Rest", 0, 0),
            _day("Sun_Z1", 50, I_Z1),
        ]
        return (
            load_wk(28, 24)
            + load_wk(32, 24)
            + load_wk(28, 24)
            + wk4
            + load_wk(28, 24)
            + load_wk(32, 24)
            + load_wk(28, 24)
            + wk8
        )

    raise ValueError(f"Unknown mesocycle kind: {kind!r}")


def _build_programs() -> Dict[str, TrainingProgram]:
    pyr = _build_mesocycle("PYR")
    pol = _build_mesocycle("POL")
    return {
        "PYR": TrainingProgram(name="Filipas 2022 PYR (16 wk)", phases=pyr + pyr),
        "POL": TrainingProgram(name="Filipas 2022 POL (16 wk)", phases=pol + pol),
        "PYR_POL": TrainingProgram(name="Filipas 2022 PYR->POL (16 wk)", phases=pyr + pol),
        "POL_PYR": TrainingProgram(name="Filipas 2022 POL->PYR (16 wk)", phases=pol + pyr),
    }


def _simulate_all_arms(data: Dict[str, Any]) -> Dict[str, Dict[str, Any]]:
    cohort_cfg = data.get("cohort_baseline", {})
    cohort = cohort_cfg.get("category", "trained")
    overrides = cohort_cfg.get("overrides") or None
    r_adapt = load_adaptation_model()
    programs = _build_programs()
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


def _mid_to_post_ratio(sim: Dict[str, Any], key: str) -> float:
    mid = float(sim["phase_snapshots"][55][key])
    post = float(sim["phase_snapshots"][-1][key])
    return post / mid


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    sims = _simulate_all_arms(data)

    pol_m2p = _mid_to_post_ratio(sims["POL"], "VO2_max_scale")
    p2p_m2p = _mid_to_post_ratio(sims["PYR_POL"], "VO2_max_scale")
    pyr_vbla4 = float(sims["PYR"]["fold_changes"]["Maintained_Power_scale"])
    p2p_vbla4 = float(sims["PYR_POL"]["fold_changes"]["Maintained_Power_scale"])

    obs_map = {
        "pyr_vo2peak_16wk_fold": float(sims["PYR"]["fold_changes"]["VO2_max_scale"]),
        "pol_vo2peak_16wk_fold": float(sims["POL"]["fold_changes"]["VO2_max_scale"]),
        "pyr_to_pol_vo2peak_16wk_fold": float(sims["PYR_POL"]["fold_changes"]["VO2_max_scale"]),
        "pol_to_pyr_vo2peak_16wk_fold": float(sims["POL_PYR"]["fold_changes"]["VO2_max_scale"]),
        "pol_vo2peak_mid_to_post_fold": pol_m2p,
        "pyr_to_pol_vo2peak_mid_to_post_fold": p2p_m2p,
        "pyr_vbla4_16wk_fold": pyr_vbla4,
        "pol_vbla4_16wk_fold": float(sims["POL"]["fold_changes"]["Maintained_Power_scale"]),
        "pyr_to_pol_vbla4_16wk_fold": p2p_vbla4,
        "pol_to_pyr_vbla4_16wk_fold": float(sims["POL_PYR"]["fold_changes"]["Maintained_Power_scale"]),
        "pyr_to_pol_minus_pol_vo2peak_mid_to_post_diff": p2p_m2p - pol_m2p,
        "pyr_to_pol_minus_pyr_vbla4_16wk_diff": p2p_vbla4 - pyr_vbla4,
    }

    results: List[Dict[str, Any]] = []
    for pkey, obs_val in obs_map.items():
        pspec = data["parameters"][pkey]
        plo, phi = float(pspec["confidence_interval"][0]), float(pspec["confidence_interval"][1])
        passed = plo <= obs_val <= phi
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
            "passed": passed,
            "description": pspec["description"],
        })
    return results


def run_structural_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    sims = _simulate_all_arms(data)

    vo2 = {arm: float(sims[arm]["fold_changes"]["VO2_max_scale"]) for arm in ("PYR", "POL", "PYR_POL", "POL_PYR")}
    mp = {arm: float(sims[arm]["fold_changes"]["Maintained_Power_scale"]) for arm in ("PYR", "POL", "PYR_POL", "POL_PYR")}
    pol_m2p = _mid_to_post_ratio(sims["POL"], "VO2_max_scale")
    p2p_m2p = _mid_to_post_ratio(sims["PYR_POL"], "VO2_max_scale")

    c1_pass = (
        vo2["PYR_POL"] >= vo2["POL"]
        and mp["PYR_POL"] > max(mp["PYR"], mp["POL"], mp["POL_PYR"])
    )
    c1_obs = (
        f"VO2 fold: PYR={vo2['PYR']:.3f}, POL={vo2['POL']:.3f}, PYR->POL={vo2['PYR_POL']:.3f}, POL->PYR={vo2['POL_PYR']:.3f} | "
        f"MaintPwr fold: PYR={mp['PYR']:.3f}, POL={mp['POL']:.3f}, PYR->POL={mp['PYR_POL']:.3f}, POL->PYR={mp['POL_PYR']:.3f}"
    )

    c2_pass = p2p_m2p > pol_m2p + 0.015
    c2_obs = f"Mid->Post VO2 fold: PYR->POL={p2p_m2p:.3f} vs POL={pol_m2p:.3f} (diff={p2p_m2p - pol_m2p:+.3f})"

    sc = data["structural_constraints"]
    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": sc[0]["id"],
            "rule": sc[0]["rule"],
            "criterion": sc[0]["criterion"],
            "observed": c1_obs,
            "passed": c1_pass,
        },
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": sc[1]["id"],
            "rule": sc[1]["rule"],
            "criterion": sc[1]["criterion"],
            "observed": c2_obs,
            "passed": c2_pass,
        },
    ]


def run_distributional_checks(mc_samples: int = 100, seed: int = 42) -> Dict[str, Any]:
    """Check that the model's 95% Monte Carlo predictive interval contains the empirical
    population spread (mean +/- SD) reported for 16-week VO2peak fold changes across all four arms.
    """
    data = load_numbers()
    cohort_cfg = data.get("cohort_baseline", {})
    cohort = cohort_cfg.get("category", "trained")
    overrides = cohort_cfg.get("overrides") or None
    programs = _build_programs()
    meas_cv = {"VO2_max_scale": 0.025}

    arm_param_map = (
        ("PYR", "pyr_vo2peak_16wk_fold", seed),
        ("POL", "pol_vo2peak_16wk_fold", seed + 1),
        ("PYR_POL", "pyr_to_pol_vo2peak_16wk_fold", seed + 2),
        ("POL_PYR", "pol_to_pyr_vo2peak_16wk_fold", seed + 3),
    )

    arm_stats: Dict[str, Dict[str, Any]] = {}
    all_ok = True
    for arm_key, param_key, arm_seed in arm_param_map:
        res = simulate_training_program_mc(
            programs[arm_key],
            cohort=cohort,
            initial_state=overrides,
            n_samples=mc_samples,
            seed=arm_seed,
            steps_per_day=1,
            measurement_cv_spec=meas_cv,
        )
        ci = res["mc_fold_ci"]["VO2_max_scale"]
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


def test_filipas_2022_pyramidal_vs_polarized():
    recs = run_checks()
    failed = [r for r in recs if not r["passed"]]
    assert not failed, f"Failed parameter checks: {[(r['param_key'], round(r['model_value'], 4), r['ci_min'], r['ci_max']) for r in failed]}"
    srecs = run_structural_checks()
    sfailed = [r for r in srecs if not r["passed"]]
    assert not sfailed, f"Failed structural checks: {[(r['constraint_id'], r['observed']) for r in sfailed]}"
