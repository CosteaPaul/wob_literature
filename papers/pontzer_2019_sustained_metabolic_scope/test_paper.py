"""Validation of Pontzer (2016) & Thurber/Pontzer (2019) Constrained Metabolic Scope & Overtraining."""
from pathlib import Path
from typing import Any, Dict, List
import yaml

from wob_physio import load_adaptation_model
from wob_physio.training import TrainingProgram, simulate_training_program

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def run_checks(r=None) -> List[Dict[str, Any]]:
    """Validate baseline metabolic scope, SusMS_ceiling, and Constrained TEE compensation."""
    data = load_numbers()
    r_adapt = load_adaptation_model()

    # 1. Rest / habitual daily scope
    prog_rest = TrainingProgram.from_dict({
        "name": "Habitual Rest",
        "phases": [{"name": "Rest", "weeks": 1.0, "modality": "rest"}],
    })
    res_rest = simulate_training_program(prog_rest, r_adapt=r_adapt, cohort="untrained")
    rest_scope = float(res_rest["final_state"]["Additive_Scope"])
    untrained_ceil = float(res_rest["final_state"]["SusMS_ceiling"])

    # 2. High-volume endurance load (RAUSA-like 6d/wk marathon workload) to measure Constrained TEE compensation
    prog_rausa = TrainingProgram.from_dict({
        "name": "RAUSA High-Volume Endurance",
        "phases": [{
            "name": "High Volume",
            "weeks": 8.0,
            "modality": "cycling",
            "aerobic_sessions_per_week": 6.0,
            "aerobic_duration_min": 180.0,
            "aerobic_intensity": 0.75,
            "progressive_overload": False,
        }],
    })
    res_rausa = simulate_training_program(prog_rausa, r_adapt=r_adapt, cohort="recreationally_active")
    fs_rausa = res_rausa["final_state"]
    met_comp = float(fs_rausa["Additive_Scope"] - fs_rausa["SusMS"])

    observed_map = {
        "habitual_resting_daily_scope_bmr": rest_scope,
        "sustained_metabolic_scope_ceiling_untrained_bmr": untrained_ceil,
        "rausa_metabolic_compensation_scope_reduction_bmr": met_comp,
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
    r_adapt = load_adaptation_model()
    recreational_rower = {
        "fitness_cohort": "recreationally_active",
        "strength_legs": 1.261,
        "strength_lower_back": 1.281,
        "strength_upper_back": 1.378,
        "strength_arms": 1.371,
    }

    # 1. Compare Untrained vs Elite (Pogačar) on a 20h/wk cycling workload at fixed absolute power
    prog_20h = TrainingProgram.from_dict({
        "name": "20h/wk Pro Cycling",
        "phases": [{
            "name": "20h/wk Cycling",
            "weeks": 8.0,
            "modality": "cycling",
            "aerobic_sessions_per_week": 7.0,
            "aerobic_duration_min": 171.4,
            "aerobic_intensity": 0.80,
            "progressive_overload": False,
        }],
    })
    res_untrained = simulate_training_program(prog_20h, r_adapt=r_adapt, cohort="untrained")
    res_elite = simulate_training_program(prog_20h, r_adapt=r_adapt, cohort="elite")

    untrained_day1_scope = float(res_untrained["trajectory"]["Additive_Scope"][1])
    untrained_day1_ceil = float(res_untrained["trajectory"]["SusMS_ceiling"][1])
    elite_peak_ot = float(max(res_elite["trajectory"]["Overtraining_load"]))

    # 2. Compare Ambitious Sustainable Concurrent Program vs Overtrained Concurrent Program on Paul
    prog_ambitious = TrainingProgram.from_dict({
        "name": "Ambitious Sustainable",
        "phases": [{
            "name": "8-wk Ambitious",
            "weeks": 8.0,
            "modality": "cycling",
            "aerobic_sessions_per_week": 5.0,
            "aerobic_duration_min": 60.0,
            "aerobic_intensity": 0.82,
            "progressive_overload": True,
            "resistance_load": {"arms": 0.88, "upper_back": 0.88},
            "resistance_sets_norm": {"arms": 1.4, "upper_back": 1.4},
        }],
    })
    prog_overtrained = TrainingProgram.from_dict({
        "name": "Overtrained Absurd",
        "phases": [{
            "name": "8-wk Overtrained",
            "weeks": 8.0,
            "modality": "cycling",
            "aerobic_sessions_per_week": 7.0,
            "aerobic_duration_min": 180.0,
            "aerobic_intensity": 0.95,
            "progressive_overload": True,
            "resistance_load": {"arms": 0.95, "upper_back": 0.95},
            "resistance_sets_norm": {"arms": 3.5, "upper_back": 3.5},
        }],
    })
    res_amb = simulate_training_program(prog_ambitious, r_adapt=r_adapt, athlete=recreational_rower)
    res_ot = simulate_training_program(prog_overtrained, r_adapt=r_adapt, athlete=recreational_rower)

    amb_vo2 = float(res_amb["fold_changes"]["VO2_max_scale"])
    ot_vo2 = float(res_ot["fold_changes"]["VO2_max_scale"])
    amb_1rm = float(res_amb["fold_changes"]["arms_Strength_1RM"])
    ot_1rm = float(res_ot["fold_changes"]["arms_Strength_1RM"])

    passed = (
        elite_peak_ot < 0.02
        and untrained_day1_scope > untrained_day1_ceil
        and ot_vo2 < amb_vo2
        and ot_1rm < amb_1rm
    )
    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": data["structural_constraints"][0]["id"],
            "rule": data["structural_constraints"][0]["rule"],
            "criterion": data["structural_constraints"][0]["criterion"],
            "observed": (
                f"20h/wk: Elite Peak_OT={elite_peak_ot:.2f} vs Untrained Scope={untrained_day1_scope:.2f}x > Ceil={untrained_day1_ceil:.2f}x; "
                f"Paul 8wk: Ambitious(VO2={amb_vo2:.3f}x, Bench={amb_1rm:.3f}x) > Overtrained(VO2={ot_vo2:.3f}x, Bench={ot_1rm:.3f}x)"
            ),
            "passed": passed,
        }
    ]


def test_pontzer_2019_metabolic_scope():
    run_checks()
    run_structural_checks()
