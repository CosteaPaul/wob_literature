"""Self-contained validation tests for Ronnestad et al. (2025) Eur J Sport Sci 25:e70067.

Within-subject crossover in n = 22 well-trained/professional cyclists (age 19.2 +/- 3.6 yr,
baseline VO2max 69.5 +/- 6.0 mL/kg/min before MIT and 71.1 +/- 6.5 mL/kg/min before HIT):
  - MIT block: 6 sessions in 7 days (70-72 min work @ 78.1% VO2max) + 6 days active recovery
  - HIT block: 5 sessions in 6 days (5 x 8.75 min of 30s/15s = 29.2 min high-intensity work
               @ 90% HRmax / 92% work-bout VO2max) + 6 days active recovery
"""
from pathlib import Path
from typing import Any, Dict, List
import yaml

from wob_physio.model import load_adaptation_model
from wob_physio.training import TrainingPhase, TrainingProgram, simulate_training_program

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


def _simulate_blocks(data: Dict[str, Any]) -> Dict[str, Dict[str, Any]]:
    cohort_cfg = data.get("cohort_baseline", {})
    cohort = cohort_cfg.get("category", "trained")
    r_adapt = load_adaptation_model()

    recovery_6d = [
        _day("Rec1_Rest", 0, 0),
        _day("Rec2_LIT", 30, 0.65),
        _day("Rec3_LIT", 60, 0.65),
        _day("Rec4_Mixed", 40, 0.72),
        _day("Rec5_Rest", 0, 0),
        _day("Rec6_Mixed", 40, 0.72),
    ]

    mit_days = [
        _day("MIT1_7x10", 70, 0.781),
        _day("MIT2_6x12", 72, 0.781),
        _day("MIT3_5x14", 70, 0.781),
        _day("Rest", 0, 0),
        _day("MIT4_7x10", 70, 0.781),
        _day("MIT5_5x14", 70, 0.781),
        _day("MIT6_6x12", 72, 0.781),
    ] + recovery_6d

    # 5 x 8.75 min of 30s ON / 15s OFF = 29.2 min effective high-intensity work @ ~92% VO2max (90% HRmax)
    hit_days = [
        _day("HIT1", 29.2, 0.92),
        _day("HIT2", 29.2, 0.92),
        _day("HIT3", 29.2, 0.92),
        _day("Rest", 0, 0),
        _day("HIT4", 29.2, 0.92),
        _day("HIT5", 29.2, 0.92),
    ] + recovery_6d

    mit_sim = simulate_training_program(
        TrainingProgram(name="Ronnestad 2025 MIT block + 6d recov", phases=mit_days),
        r_adapt=r_adapt,
        cohort=cohort,
        initial_state={"VO2_max_scale": 69.5 / 43.2},
        steps_per_day=1,
    )
    hit_sim = simulate_training_program(
        TrainingProgram(name="Ronnestad 2025 HIT block + 6d recov", phases=hit_days),
        r_adapt=r_adapt,
        cohort=cohort,
        initial_state={"VO2_max_scale": 71.1 / 43.2},
        steps_per_day=1,
    )
    return {"MIT": mit_sim, "HIT": hit_sim}


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    sims = _simulate_blocks(data)

    obs_map = {
        "mit_vo2max_fold": float(sims["MIT"]["fold_changes"]["VO2_max_scale"]),
        "mit_po4mmol_fold": float(sims["MIT"]["fold_changes"]["Maintained_Power_scale"]),
        "hit_vo2max_fold": float(sims["HIT"]["fold_changes"]["VO2_max_scale"]),
        "hit_po4mmol_fold": float(sims["HIT"]["fold_changes"]["Maintained_Power_scale"]),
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
            "reported_se": pspec["reported_se"],
            "ci_min": plo,
            "ci_max": phi,
            "passed": passed,
            "description": pspec["description"],
        })
    return results


def run_structural_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    sims = _simulate_blocks(data)

    mit_vo2 = float(sims["MIT"]["fold_changes"]["VO2_max_scale"])
    hit_vo2 = float(sims["HIT"]["fold_changes"]["VO2_max_scale"])
    mit_mp = float(sims["MIT"]["fold_changes"]["Maintained_Power_scale"])
    hit_mp = float(sims["HIT"]["fold_changes"]["Maintained_Power_scale"])

    passed = (mit_mp > hit_mp > 1.0) and (hit_vo2 > mit_vo2)
    obs = f"VO2 fold: MIT={mit_vo2:.3f}, HIT={hit_vo2:.3f} | MaintPwr fold: MIT={mit_mp:.3f}, HIT={hit_mp:.3f}"
    sc = data["structural_constraints"][0]
    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": sc["id"],
            "rule": sc["rule"],
            "criterion": sc["criterion"],
            "observed": obs,
            "passed": passed,
        }
    ]


def test_ronnestad_2025_mit_vs_hit_block():
    recs = run_checks()
    failed = [r for r in recs if not r["passed"]]
    assert not failed, f"Failed parameter checks: {[(r['param_key'], round(r['model_value'], 4), r['ci_min'], r['ci_max']) for r in failed]}"
    srecs = run_structural_checks()
    sfailed = [r for r in srecs if not r["passed"]]
    assert not sfailed, f"Failed structural checks: {[(r['constraint_id'], r['observed']) for r in sfailed]}"
