"""Self-contained heavy-resistance hypertrophy & mitochondrial dilution tests for Lüthi et al. (1986)."""
from pathlib import Path
from typing import Any, Dict, List
import yaml

from utils.model import load_global_model
from utils.training import (
    TrainingProgram,
    apply_adaptation_to_metabolic_model,
    simulate_training_program,
)

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def run_checks(r=None) -> List[Dict[str, Any]]:
    """Validate Lüthi et al. (1986) 6-wk heavy resistance hypertrophy (+8.4-10%) and -9.6% mitochondrial dilution."""
    data = load_numbers()
    cohort_cfg = data.get("cohort_baseline", {})
    prog = TrainingProgram.from_dict(data["training_program"])
    res = simulate_training_program(
        prog,
        cohort=cohort_cfg.get("category", "untrained"),
        initial_state=cohort_cfg.get("overrides") or None,
    )
    fc = res["fold_changes"]

    observed_map = {
        "vl_myofibrillar_csa_6wk_fold": float(fc["M_legs_A_CSA_total"]),
        "vl_absolute_mito_volume_6wk_fold": float(fc["M_legs_V_mito_total"]),
        "vl_mito_density_dilution_6wk_fold": float(fc["legs_Vv_mito"]),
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

    # Verify that transferring this hypertrophied state into main.ant dilutes M_legs_Slow_N_mito & M_legs_Fast_N_mito
    # while increasing M_legs_EffectiveMaxPower
    if r is None:
        r = load_global_model()
    else:
        r.resetAll()
    base_max_p = float(r["M_legs_EffectiveMaxPower"])
    base_slow_n = float(r["M_legs_Slow_N_mito"])

    apply_adaptation_to_metabolic_model(res, r_fast=r)
    assert float(r["M_legs_EffectiveMaxPower"]) > base_max_p * 1.05
    assert float(r["M_legs_Slow_N_mito"]) < base_slow_n * 0.95
    r.resetAll()

    return records


def run_structural_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    cohort_cfg = data.get("cohort_baseline", {})
    prog = TrainingProgram.from_dict(data["training_program"])
    fs = simulate_training_program(
        prog,
        cohort=cohort_cfg.get("category", "untrained"),
        initial_state=cohort_cfg.get("overrides") or None,
    )["final_state"]
    csa = float(fs["M_legs_A_CSA_total"])
    v_abs = float(fs["M_legs_V_mito_total"])
    vv_dens = float(fs["legs_Vv_mito"])
    passed = (csa >= 1.05) and abs(v_abs - 1.0) < 1e-3 and abs(vv_dens - (v_abs / csa)) < 1e-6
    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": data["structural_constraints"][0]["id"],
            "rule": data["structural_constraints"][0]["rule"],
            "criterion": data["structural_constraints"][0]["criterion"],
            "observed": f"CSA={csa:.3f}x (+{(csa-1)*100:.1f}%), V_mito_abs={v_abs:.3f}x, Vv_mito={vv_dens:.3f}x ({(vv_dens-1)*100:.1f}%)",
            "passed": passed,
        }
    ]


def test_luthi_1986():
    run_checks()
    run_structural_checks()
