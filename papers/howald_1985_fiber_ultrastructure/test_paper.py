"""Self-contained fiber-type mitochondrial adaptation tests for Howald et al. (1985)."""
from pathlib import Path
from typing import Any, Dict, List
import yaml

from utils.training import TrainingProgram, simulate_training_program
from wob_physio.model import load_adaptation_model

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def _adaptation_model(r):
    model = load_adaptation_model(compressed=r is None or r._compressed)
    if model._compressed:
        raise NotImplementedError("Type I and II mitochondrial growth require separate adaptation histories")
    return model


def run_checks(r=None) -> List[Dict[str, Any]]:
    """Validate Howald et al. (1985) Type I (+35%) and Type II (+35-55%) mitochondrial biogenesis."""
    data = load_numbers()
    cohort_cfg = data.get("cohort_baseline", {})
    prog = TrainingProgram.from_dict(data["training_program"])
    res = simulate_training_program(
        prog,
        r_adapt=_adaptation_model(r),
        cohort=cohort_cfg.get("category", "untrained"),
        initial_state=cohort_cfg.get("overrides") or None,
    )
    fc = res["fold_changes"]

    observed_map = {
        "type1_slow_mito_6wk_fold": float(fc["M_legs_Slow_V_mito_norm"]),
        "type2_fast_mito_6wk_fold": float(fc["M_legs_Fast_V_mito_norm"]),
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

    assert float(fc["M_legs_Fast_V_mito_norm"]) > float(fc["M_legs_Slow_V_mito_norm"])
    assert float(fc["arms_Vv_mito"]) <= 1.05
    return records


def run_structural_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    cohort_cfg = data.get("cohort_baseline", {})
    prog = TrainingProgram.from_dict(data["training_program"])
    fs = simulate_training_program(
        prog,
        r_adapt=_adaptation_model(r),
        cohort=cohort_cfg.get("category", "untrained"),
        initial_state=cohort_cfg.get("overrides") or None,
    )["final_state"]
    s_mito = float(fs["M_legs_Slow_V_mito_norm"])
    f_mito = float(fs["M_legs_Fast_V_mito_norm"])
    a_mito = float(fs["arms_Vv_mito"])
    passed = (s_mito >= 1.25) and (f_mito >= 1.35) and (a_mito <= 1.05)
    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": data["structural_constraints"][0]["id"],
            "rule": data["structural_constraints"][0]["rule"],
            "criterion": data["structural_constraints"][0]["criterion"],
            "observed": f"Legs Slow={s_mito:.3f}x, Legs Fast={f_mito:.3f}x, Arms={a_mito:.3f}x",
            "passed": passed,
        }
    ]


def test_howald_1985():
    run_checks()
    run_structural_checks()
