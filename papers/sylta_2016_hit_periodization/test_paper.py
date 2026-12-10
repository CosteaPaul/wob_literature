"""Self-contained validation tests for Sylta et al. (2016) Med Sci Sports Exerc 48:2165-2174.

Compares three 12-week, load-matched high-intensity periodization models in well-trained
male cyclists (n = 63 analysed, baseline VO2peak = 61.3 +/- 5.8 mL/kg/min, ~10.1 h/wk):
  - INC (n = 23): Increasing HIT intensity (4x16 min -> 4x8 min -> 4x4 min; Lydiard-like)
  - DEC (n = 20): Decreasing HIT intensity (4x4 min -> 4x8 min -> 4x16 min; reverse)
  - MIX (n = 20): Mixed HIT distribution (rotated 4x16 / 4x8 / 4x4 across all 3 mesocycles)
"""
from pathlib import Path
from typing import Any, Dict, List, Tuple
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


def _build_sylta_programs() -> Dict[str, TrainingProgram]:
    """Construct the 12-week (84-day) protocol from Sylta et al. (2016) Fig. 1, Table 1 & Table 2.

    Three 4-week mesocycles:
      - Week 1: medium LIT + 2 supervised HIT sessions
      - Weeks 2 & 3: high LIT + 3 supervised HIT sessions
      - Week 4: 50% LIT deload + 1 physiological test session
    Interval prescriptions (Table 1):
      - 4x16 min (64 min work): 4.7 mmol/L, 86% HRmean, 97% P4mM  -> ~82% VO2peak
      - 4x8  min (32 min work): 9.2 mmol/L, 88% HRmean, 106% P4mM -> ~88% VO2peak
      - 4x4  min (16 min work): 12.7 mmol/L, 89% HRmean, 118% P4mM -> ~93% VO2peak
    """
    I_LIT = 0.67
    S_16: Tuple[float, float] = (64.0, 0.82)
    S_08: Tuple[float, float] = (32.0, 0.88)
    S_04: Tuple[float, float] = (16.0, 0.93)

    def make_mesocycle(hit_seq: List[Tuple[float, float]]) -> List[TrainingPhase]:
        assert len(hit_seq) == 8
        wk1 = [
            _day("LIT", 90, I_LIT),
            _day("HIT", *hit_seq[0]),
            _day("LIT", 110, I_LIT),
            _day("REST", 0, 0),
            _day("HIT", *hit_seq[1]),
            _day("LIT", 150, I_LIT),
            _day("LIT", 120, I_LIT),
        ]
        wk2 = [
            _day("HIT", *hit_seq[2]),
            _day("LIT", 120, I_LIT),
            _day("HIT", *hit_seq[3]),
            _day("REST", 0, 0),
            _day("HIT", *hit_seq[4]),
            _day("LIT", 180, I_LIT),
            _day("LIT", 150, I_LIT),
        ]
        wk3 = [
            _day("HIT", *hit_seq[5]),
            _day("LIT", 120, I_LIT),
            _day("HIT", *hit_seq[6]),
            _day("REST", 0, 0),
            _day("HIT", *hit_seq[7]),
            _day("LIT", 180, I_LIT),
            _day("LIT", 150, I_LIT),
        ]
        wk4 = [
            _day("LIT", 60, I_LIT),
            _day("REST", 0, 0),
            _day("TEST", 25, 0.88),
            _day("REST", 0, 0),
            _day("LIT", 80, I_LIT),
            _day("LIT", 90, I_LIT),
            _day("REST", 0, 0),
        ]
        return wk1 + wk2 + wk3 + wk4

    inc_days = make_mesocycle([S_16] * 8) + make_mesocycle([S_08] * 8) + make_mesocycle([S_04] * 8)
    dec_days = make_mesocycle([S_04] * 8) + make_mesocycle([S_08] * 8) + make_mesocycle([S_16] * 8)
    mix_pattern = [S_16, S_08, S_04] * 8
    mix_days = (
        make_mesocycle(mix_pattern[0:8])
        + make_mesocycle(mix_pattern[8:16])
        + make_mesocycle(mix_pattern[16:24])
    )
    return {
        "INC": TrainingProgram(name="Sylta 2016 INC (12 wk)", phases=inc_days),
        "DEC": TrainingProgram(name="Sylta 2016 DEC (12 wk)", phases=dec_days),
        "MIX": TrainingProgram(name="Sylta 2016 MIX (12 wk)", phases=mix_days),
    }


def _simulate_all_arms(data: Dict[str, Any]) -> Dict[str, Dict[str, Any]]:
    cohort_cfg = data.get("cohort_baseline", {})
    cohort = cohort_cfg.get("category", "trained")
    overrides = cohort_cfg.get("overrides") or None
    r_adapt = load_adaptation_model()
    programs = _build_sylta_programs()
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

    obs_map = {
        "inc_vo2peak_12wk_fold": float(sims["INC"]["fold_changes"]["VO2_max_scale"]),
        "dec_vo2peak_12wk_fold": float(sims["DEC"]["fold_changes"]["VO2_max_scale"]),
        "mix_vo2peak_12wk_fold": float(sims["MIX"]["fold_changes"]["VO2_max_scale"]),
        "inc_p4mm_12wk_fold": float(sims["INC"]["fold_changes"]["Maintained_Power_scale"]),
        "dec_p4mm_12wk_fold": float(sims["DEC"]["fold_changes"]["Maintained_Power_scale"]),
        "mix_p4mm_12wk_fold": float(sims["MIX"]["fold_changes"]["Maintained_Power_scale"]),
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
    sims = _simulate_all_arms(data)

    vo2 = {arm: float(sims[arm]["fold_changes"]["VO2_max_scale"]) for arm in ("INC", "DEC", "MIX")}
    mp = {arm: float(sims[arm]["fold_changes"]["Maintained_Power_scale"]) for arm in ("INC", "DEC", "MIX")}

    passed = (
        min(vo2.values()) > 1.015
        and abs(vo2["INC"] - vo2["DEC"]) <= 0.03
        and abs(mp["INC"] - mp["DEC"]) <= 0.03
    )
    obs = (
        f"VO2 fold: INC={vo2['INC']:.3f}, DEC={vo2['DEC']:.3f}, MIX={vo2['MIX']:.3f} (|INC-DEC|={abs(vo2['INC']-vo2['DEC']):.3f}) | "
        f"MaintPwr fold: INC={mp['INC']:.3f}, DEC={mp['DEC']:.3f}, MIX={mp['MIX']:.3f} (|INC-DEC|={abs(mp['INC']-mp['DEC']):.3f})"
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
            "observed": obs,
            "passed": passed,
        }
    ]


def test_sylta_2016_hit_periodization():
    recs = run_checks()
    failed = [r for r in recs if not r["passed"]]
    assert not failed, f"Failed parameter checks: {[(r['param_key'], round(r['model_value'], 4), r['ci_min'], r['ci_max']) for r in failed]}"
    srecs = run_structural_checks()
    sfailed = [r for r in srecs if not r["passed"]]
    assert not sfailed, f"Failed structural checks: {[(r['constraint_id'], r['observed']) for r in sfailed]}"
