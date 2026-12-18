"""Validation tests for Kubo et al. (2010, J Strength Cond Res) muscle vs. tendon time-course."""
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
    assert "M_legs_Tendon_stiffness" in available, (
        "Model does not yet expose tendon stiffness remodeling state (M_legs_Tendon_stiffness)"
    )

    cohort = data.get("cohort_baseline", {}).get("category", "untrained")
    prog = TrainingProgram.from_dict(data["training_program"])
    res = simulate_training_program(
        prog,
        r_adapt=r_adapt,
        cohort=cohort,
        tracked_keys=("legs_Strength_1RM", "M_legs_Neural_drive", "M_legs_A_CSA_total", "M_legs_Tendon_stiffness"),
    )
    snaps = {s["phase_name"]: s for s in res["phase_snapshots"]}
    init_str = float(res["initial_state"]["legs_Strength_1RM"])
    init_nd = float(res["initial_state"]["M_legs_Neural_drive"])

    observed_map = {
        "knee_extensor_strength_2mo_fold": float(snaps["Month 2 Isometric Resistance"]["legs_Strength_1RM"]) / init_str,
        "knee_extensor_strength_3mo_fold": float(snaps["Month 3 Isometric Resistance"]["legs_Strength_1RM"]) / init_str,
        "neural_activation_2mo_fold": float(snaps["Month 2 Isometric Resistance"]["M_legs_Neural_drive"]) / init_nd,
        "neural_activation_3mo_fold": float(snaps["Month 3 Isometric Resistance"]["M_legs_Neural_drive"]) / init_nd,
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
        "Model does not yet expose tendon stiffness remodeling state (M_legs_Tendon_stiffness)"
    )

    cohort = data.get("cohort_baseline", {}).get("category", "untrained")
    prog = TrainingProgram.from_dict(data["training_program"])
    res = simulate_training_program(
        prog,
        r_adapt=r_adapt,
        cohort=cohort,
        tracked_keys=("M_legs_Tendon_stiffness",),
    )
    snaps = {s["phase_name"]: s for s in res["phase_snapshots"]}
    k0 = float(res["initial_state"]["M_legs_Tendon_stiffness"])
    k2 = float(snaps["Month 2 Isometric Resistance"]["M_legs_Tendon_stiffness"]) / k0
    k3 = float(snaps["Month 3 Isometric Resistance"]["M_legs_Tendon_stiffness"]) / k0
    kd2 = float(snaps["Detraining Month 2"]["M_legs_Tendon_stiffness"]) / k0
    passed = (k3 > k2) and (k3 >= 1.10) and (kd2 <= 1.05)
    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": data["structural_constraints"][0]["id"],
            "rule": data["structural_constraints"][0]["rule"],
            "criterion": data["structural_constraints"][0]["criterion"],
            "observed": f"Tendon_stiffness fold: 2mo={k2:.3f}, 3mo={k3:.3f}, detrain_2mo={kd2:.3f}",
            "passed": passed,
        }
    ]


def test_kubo_2010():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [
        f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]"
        for x in recs if not x["passed"]
    ]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)
