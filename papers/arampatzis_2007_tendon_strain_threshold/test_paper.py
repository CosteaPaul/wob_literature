"""Validation tests for Arampatzis et al. (2007, J Exp Biol) tendon cyclic strain threshold."""
from pathlib import Path
from typing import Any, Dict, List
import yaml

from wob_physio.model import load_adaptation_model
from wob_physio.training import TrainingProgram, simulate_training_program

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    r_adapt = load_adaptation_model()
    available = set(r_adapt.getGlobalParameterIds()) | set(r_adapt.getFloatingSpeciesIds())
    assert "M_legs_Tendon_stiffness" in available and "M_legs_Tendon_strain_pct" in available, (
        "Model does not yet expose tendon strain and stiffness states (M_legs_Tendon_strain_pct, M_legs_Tendon_stiffness)"
    )

    cohort = data.get("cohort_baseline", {}).get("category", "recreationally_active")
    progs = data["training_programs"]
    res_lo = simulate_training_program(
        TrainingProgram.from_dict(progs["low_strain_14wk"]),
        r_adapt=r_adapt,
        cohort=cohort,
        tracked_keys=("M_legs_Tendon_strain_pct", "M_legs_Tendon_stiffness"),
    )
    res_hi = simulate_training_program(
        TrainingProgram.from_dict(progs["high_strain_14wk"]),
        r_adapt=r_adapt,
        cohort=cohort,
        tracked_keys=("M_legs_Tendon_strain_pct", "M_legs_Tendon_stiffness"),
    )
    observed_map = {
        "low_strain_magnitude_pct": float(res_lo["final_state"]["M_legs_Tendon_strain_pct"]),
        "high_strain_magnitude_pct": float(res_hi["final_state"]["M_legs_Tendon_strain_pct"]),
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
    r_adapt = load_adaptation_model()
    available = set(r_adapt.getGlobalParameterIds()) | set(r_adapt.getFloatingSpeciesIds())
    assert "M_legs_Tendon_stiffness" in available, (
        "Model does not yet expose tendon stiffness state (M_legs_Tendon_stiffness)"
    )

    cohort = data.get("cohort_baseline", {}).get("category", "recreationally_active")
    progs = data["training_programs"]
    res_lo = simulate_training_program(
        TrainingProgram.from_dict(progs["low_strain_14wk"]),
        r_adapt=r_adapt,
        cohort=cohort,
        tracked_keys=("M_legs_Tendon_stiffness",),
    )
    res_hi = simulate_training_program(
        TrainingProgram.from_dict(progs["high_strain_14wk"]),
        r_adapt=r_adapt,
        cohort=cohort,
        tracked_keys=("M_legs_Tendon_stiffness",),
    )
    k_lo = float(res_lo["fold_changes"]["M_legs_Tendon_stiffness"])
    k_hi = float(res_hi["fold_changes"]["M_legs_Tendon_stiffness"])
    passed = (k_hi >= 1.12) and (k_lo <= 1.04)
    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": data["structural_constraints"][0]["id"],
            "rule": data["structural_constraints"][0]["rule"],
            "criterion": data["structural_constraints"][0]["criterion"],
            "observed": f"Tendon_stiffness 14wk fold: low_strain={k_lo:.3f}x, high_strain={k_hi:.3f}x",
            "passed": passed,
        }
    ]


def test_arampatzis_2007():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [
        f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]"
        for x in recs if not x["passed"]
    ]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)
