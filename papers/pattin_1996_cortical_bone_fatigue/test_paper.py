"""Validation tests for Pattin, Caler & Carter (1996, J Biomech) cortical bone cyclic fatigue law."""
from pathlib import Path
from typing import Any, Dict, List
import yaml

from wob_physio.model import load_adaptation_model

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    r_adapt = load_adaptation_model()
    available = set(r_adapt.getGlobalParameterIds()) | set(r_adapt.getFloatingSpeciesIds())
    required = (
        "Bone_eps_crit_tensile_ue",
        "Bone_eps_crit_comp_ue",
        "Bone_m_tensile",
        "Bone_m_comp",
    )
    missing = [k for k in required if k not in available]
    assert not missing, f"Model does not yet expose cortical bone fatigue parameters: {missing}"

    observed_map = {
        "bone_tensile_damage_strain_threshold_ue": float(r_adapt["Bone_eps_crit_tensile_ue"]),
        "bone_compressive_damage_strain_threshold_ue": float(r_adapt["Bone_eps_crit_comp_ue"]),
        "bone_tensile_fatigue_exponent": float(r_adapt["Bone_m_tensile"]),
        "bone_compressive_fatigue_exponent": float(r_adapt["Bone_m_comp"]),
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
    passed = (
        recs["bone_tensile_fatigue_exponent"] >= 5.0
        and recs["bone_compressive_fatigue_exponent"] >= 4.1
        and recs["bone_tensile_damage_strain_threshold_ue"] < recs["bone_compressive_damage_strain_threshold_ue"]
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
                f"eps_crit=({recs['bone_tensile_damage_strain_threshold_ue']:.0f}, "
                f"{recs['bone_compressive_damage_strain_threshold_ue']:.0f}) ue, "
                f"m=({recs['bone_tensile_fatigue_exponent']:.2f}, {recs['bone_compressive_fatigue_exponent']:.2f})"
            ),
            "passed": passed,
        }
    ]


def test_pattin_1996():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [
        f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]"
        for x in recs if not x["passed"]
    ]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)
