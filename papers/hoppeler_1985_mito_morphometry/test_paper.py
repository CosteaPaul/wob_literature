"""Self-contained structural & morphometric tests for Hoppeler et al. (1985)."""
from pathlib import Path
from typing import Any, Dict, List, Tuple
import numpy as np
import yaml

from utils.model import load_global_model
from wob_physio.model import muscle_pools
from utils.training import (
    TrainingProgram,
    apply_adaptation_to_metabolic_model,
    simulate_training_program,
)

HERE = Path(__file__).resolve().parent
MUSCLE_MODULES = ("M", "M_legs", "M_lower_back", "M_upper_back", "M_arms")


def _density_folds(r, mult):
    keys = [f"{m}_{p}_N_mito" for m in MUSCLE_MODULES for p in muscle_pools(r._compressed)]
    baseline = np.array([r[k] for k in keys])
    phenotype = [r[f"{m}_alpha_slow"] for m in MUSCLE_MODULES]
    r.athlete_mito_scale = mult
    folds = np.array([r[k] for k in keys]) / baseline
    assert phenotype == [r[f"{m}_alpha_slow"] for m in MUSCLE_MODULES]
    return folds


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def run_checks(r=None) -> List[Dict[str, Any]]:
    """Validate Hoppeler (1985) 6-wk cycling adaptation in adaptation.ant and global athlete_mito_scale."""
    data = load_numbers()
    if r is None:
        r = load_global_model()
    else:
        r.resetAll()

    results: List[Dict[str, Any]] = []
    spec = data["parameters"]["athlete_mito_scale_default"]
    lo, hi = float(spec["confidence_interval"][0]), float(spec["confidence_interval"][1])
    val = float(r["athlete_mito_scale"])
    assert lo <= val <= hi
    results.append({
        "paper_id": data["paper_id"],
        "doi": data["doi"],
        "human_verified": bool(data["human_verified"]),
        "param_key": "athlete_mito_scale_default",
        "model_param": "athlete_mito_scale",
        "model_value": val,
        "unit": spec["unit"],
        "reported_value": spec["reported_value"],
        "reported_se": spec["reported_se"],
        "ci_min": lo,
        "ci_max": hi,
        "passed": True,
        "description": spec["description"],
    })

    # Simulate the 6-week Hoppeler (1985) cycling regimen defined in numbers.yaml
    cohort_cfg = data.get("cohort_baseline", {})
    prog = TrainingProgram.from_dict(data["training_program"])
    adapt_res = simulate_training_program(
        prog,
        cohort=cohort_cfg.get("category", "untrained"),
        initial_state=cohort_cfg.get("overrides") or None,
    )
    fc = adapt_res["fold_changes"]

    dynamic_map = {
        "vl_mito_density_6wk_fold": float(fc["legs_Vv_mito"]),
        "vl_capillary_to_fiber_6wk_fold": float(fc["M_legs_Cap_ratio"]),
        "vo2max_6wk_fold": float(fc["VO2_max_scale"]),
        "maintained_power_6wk_fold": float(fc["Maintained_Power_scale"]),
    }
    for pkey, obs_val in dynamic_map.items():
        pspec = data["parameters"][pkey]
        plo, phi = float(pspec["confidence_interval"][0]), float(pspec["confidence_interval"][1])
        assert plo <= obs_val <= phi, f"{pkey}={obs_val:.4f} outside [{plo}, {phi}]"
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
            "passed": True,
            "description": pspec["description"],
        })

    # 1. Structural Rule 1: Global athlete_mito_scale propagates uniformly (+40% training test)
    mult = float(data["structural_constraints"][0]["training_mito_multiplier"])
    assert np.all(abs(_density_folds(r, mult) - mult) < 1e-9)

    # 2. Structural Rule 2: Transferring the 6-wk Hoppeler adaptation state into main.ant
    #    improves leg freshness and lowers leg lactate accumulation at 230 W
    sc2 = data["structural_constraints"][1]
    r.resetAll()
    r.GlobalPower = float(sc2["test_power_w"])
    r.simulate(0, float(sc2["duration_min"]), 40)
    f_untrained = float(r["F_legs"])
    lac_untrained = float(r["[M_legs_lactate]"])

    apply_adaptation_to_metabolic_model(adapt_res, r_fast=r)
    r.GlobalPower = float(sc2["test_power_w"])
    r.simulate(0, float(sc2["duration_min"]), 40)
    f_trained = float(r["F_legs"])
    lac_trained = float(r["[M_legs_lactate]"])

    assert (f_trained - f_untrained) >= float(sc2["min_freshness_improvement"]), (
        f"Expected 6-wk cycling adaptation to improve leg freshness by >={sc2['min_freshness_improvement']} "
        f"(got {f_untrained:.3f} -> {f_trained:.3f})"
    )
    assert (lac_untrained - lac_trained) >= float(sc2["min_lactate_reduction_mM"]), (
        f"Expected 6-wk cycling adaptation to reduce leg lactate by >={sc2['min_lactate_reduction_mM']} mM "
        f"(got {lac_untrained:.2f} -> {lac_trained:.2f} mM)"
    )

    r.resetAll()
    return results


def run_structural_checks(r=None) -> List[Dict[str, Any]]:
    """Return structured invariance records for Section 3 of REPORT.md."""
    data = load_numbers()
    if r is None:
        r = load_global_model()
    else:
        r.resetAll()

    cohort_cfg = data.get("cohort_baseline", {})
    prog = TrainingProgram.from_dict(data["training_program"])
    adapt_res = simulate_training_program(
        prog,
        cohort=cohort_cfg.get("category", "untrained"),
        initial_state=cohort_cfg.get("overrides") or None,
    )

    sc2 = data["structural_constraints"][1]
    r.resetAll()
    r.GlobalPower = float(sc2["test_power_w"])
    r.simulate(0, float(sc2["duration_min"]), 40)
    f_untrained, lac_untrained = float(r["F_legs"]), float(r["[M_legs_lactate]"])

    apply_adaptation_to_metabolic_model(adapt_res, r_fast=r)
    r.GlobalPower = float(sc2["test_power_w"])
    r.simulate(0, float(sc2["duration_min"]), 40)
    f_trained, lac_trained = float(r["F_legs"]), float(r["[M_legs_lactate]"])
    r.resetAll()
    scaling = data["structural_constraints"][0]
    mult = float(scaling["training_mito_multiplier"])
    folds = _density_folds(r, mult)
    r.resetAll()

    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": "global_athlete_mito_scale_uniform_propagation",
            "rule": data["structural_constraints"][0]["rule"],
            "criterion": scaling["criterion"],
            "observed": f"Density folds at fixed phenotype: {folds.round(4).tolist()}",
            "passed": bool(np.all(abs(folds - mult) < 1e-9)),
        },
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": "training_mito_volume_increases_maintained_aerobic_capacity",
            "rule": data["structural_constraints"][1]["rule"],
            "criterion": "At 230 W (3 min): ΔLegFreshness >= +0.08, ΔLegLac <= -0.80 mM",
            "observed": f"LegFreshness {f_untrained:.2f} -> {f_trained:.2f} (+{f_trained-f_untrained:.2f}), LegLac {lac_untrained:.2f} -> {lac_trained:.2f} mM",
            "passed": (f_trained - f_untrained) >= float(sc2["min_freshness_improvement"])
            and (lac_untrained - lac_trained) >= float(sc2["min_lactate_reduction_mM"]),
        },
    ]


def test_hoppeler_1985():
    run_checks()
    run_structural_checks()
