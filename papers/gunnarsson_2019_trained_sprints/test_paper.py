"""Self-contained trained-subject sprint vs continuous adaptation tests for Gunnarsson et al. (2019)."""
from pathlib import Path
from typing import Any, Dict, List
import yaml

from utils.training import TrainingProgram, simulate_training_program

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def run_checks(r=None) -> List[Dict[str, Any]]:
    """Validate Gunnarsson et al. (2019) C vs C+S 8-wk intervention in already-active men."""
    data = load_numbers()
    cohort_cfg = data.get("cohort_baseline", {})
    cat = cohort_cfg.get("category", "recreationally_active")
    ovr = cohort_cfg.get("overrides") or None

    res_c = simulate_training_program(
        TrainingProgram.from_dict(data["training_programs"]["group_C_continuous"]),
        cohort=cat,
        initial_state=ovr,
    )
    res_cs = simulate_training_program(
        TrainingProgram.from_dict(data["training_programs"]["group_CS_sprints"]),
        cohort=cat,
        initial_state=ovr,
    )

    observed_map = {
        "continuous_mod_vl_mito_8wk_fold": float(res_c["fold_changes"]["legs_Vv_mito"]),
        "sprint_included_type2_fast_mito_8wk_fold": float(res_cs["fold_changes"]["M_legs_Fast_V_mito_norm"]),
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
    cohort_cfg = data.get("cohort_baseline", {})
    cat = cohort_cfg.get("category", "recreationally_active")
    ovr = cohort_cfg.get("overrides") or None

    res_c = simulate_training_program(
        TrainingProgram.from_dict(data["training_programs"]["group_C_continuous"]),
        cohort=cat,
        initial_state=ovr,
    )
    res_cs = simulate_training_program(
        TrainingProgram.from_dict(data["training_programs"]["group_CS_sprints"]),
        cohort=cat,
        initial_state=ovr,
    )
    c_fast = float(res_c["fold_changes"]["M_legs_Fast_V_mito_norm"])
    cs_fast = float(res_cs["fold_changes"]["M_legs_Fast_V_mito_norm"])
    passed = (cs_fast >= 1.07) and (c_fast <= 1.02) and (cs_fast > c_fast + 0.10)
    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": data["structural_constraints"][0]["id"],
            "rule": data["structural_constraints"][0]["rule"],
            "criterion": data["structural_constraints"][0]["criterion"],
            "observed": f"Group C Fast={c_fast:.3f}x, Group C+S Fast={cs_fast:.3f}x (+{(cs_fast-1)*100:.1f}%)",
            "passed": passed,
        }
    ]


def test_gunnarsson_2019():
    run_checks()
    run_structural_checks()
