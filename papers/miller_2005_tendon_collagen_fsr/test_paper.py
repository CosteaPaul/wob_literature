"""Validation tests for Miller et al. (2005, J Physiol) tendon collagen vs. myofibrillar FSR."""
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
    assert "M_legs_Tendon_collagen_FSR_pct_h" in available, (
        "Model does not yet expose post-exercise tendon collagen FSR (M_legs_Tendon_collagen_FSR_pct_h)"
    )

    cohort = data.get("cohort_baseline", {}).get("category", "recreationally_active")
    prog = TrainingProgram.from_dict(data["training_program"])
    res = simulate_training_program(
        prog,
        r_adapt=r_adapt,
        cohort=cohort,
        tracked_keys=(
            "M_legs_Tendon_collagen_FSR_pct_h",
            "M_legs_Muscle_collagen_FSR_pct_h",
            "M_legs_MyoPS_FSR_pct_h",
        ),
    )
    snap24 = res["phase_snapshots"][0]
    observed_map = {
        "tendon_collagen_fsr_peak_24h": float(snap24["M_legs_Tendon_collagen_FSR_pct_h"]),
        "muscle_collagen_fsr_peak_24h": float(snap24["M_legs_Muscle_collagen_FSR_pct_h"]),
        "myofibrillar_fsr_peak_24h": float(snap24["M_legs_MyoPS_FSR_pct_h"]),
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
    passed = recs["tendon_collagen_fsr_peak_24h"] < recs["myofibrillar_fsr_peak_24h"]
    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": data["structural_constraints"][0]["id"],
            "rule": data["structural_constraints"][0]["rule"],
            "criterion": data["structural_constraints"][0]["criterion"],
            "observed": (
                f"Tendon_FSR_24h={recs['tendon_collagen_fsr_peak_24h']:.4f}%/h, "
                f"MyoPS_FSR_24h={recs['myofibrillar_fsr_peak_24h']:.4f}%/h"
            ),
            "passed": passed,
        }
    ]


def test_miller_2005():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [
        f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]"
        for x in recs if not x["passed"]
    ]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)
