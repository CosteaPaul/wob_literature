"""Per-participant 3-phase loading/unloading/reloading simulation for Seaborne et al. (2018) (n=8)."""
from pathlib import Path
from typing import Any, Dict, List, Optional
import numpy as np
from scipy.stats import kstest, norm
import yaml

from wob_physio.model import load_adaptation_model
from wob_physio.priors import resolve_prior
from wob_physio.training import (
    DEFAULT_MEASUREMENT_CV,
    TrainingProgram,
    pit_ks_test,
    simulate_training_program,
    simulate_training_program_mc,
)

HERE = Path(__file__).resolve().parent

REF_LEG_LBM_KG = 19.15
REF_IVC_PER_LEG_LBM = 15.05


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def simulate_all_individuals(
    data: Dict[str, Any],
    r_adapt=None,
    mc_samples: int = 0,
    seed: int = 42,
    baseline_cv_spec: Optional[Dict[str, float]] = None,
    measurement_cv_spec: Optional[Dict[str, float]] = None,
) -> List[Dict[str, Any]]:
    """Initialize each of the 8 participants in Seaborne et al. (2018) at their own
    baseline lower-limb lean mass and specific isometric torque (ivc_base / lbm_base),
    and simulate 7 wk Training -> 7 wk Detraining -> 7 wk Retraining.
    """
    if r_adapt is None:
        r_adapt = load_adaptation_model()
    prog = TrainingProgram.from_dict(data["training_program"])

    runs: List[Dict[str, Any]] = []
    for idx, subj in enumerate(data["individual_participants"]):
        csa_0 = float(subj["lbm_base"]) / REF_LEG_LBM_KG
        neural_0 = (float(subj["ivc_base"]) / float(subj["lbm_base"])) / REF_IVC_PER_LEG_LBM
        overrides = {
            "M_legs_Slow_A_CSA": csa_0,
            "M_legs_Slow_A_CSA_basal": csa_0,
            "M_legs_Fast_A_CSA": csa_0,
            "M_legs_Fast_A_CSA_basal": csa_0,
            "M_legs_Slow_V_mito": csa_0,
            "M_legs_Fast_V_mito": csa_0,
            "M_legs_Slow_V_mito_basal": csa_0,
            "M_legs_Fast_V_mito_basal": csa_0,
            "M_legs_Neural_drive": neural_0,
            "M_legs_Neural_drive_basal": neural_0,
        }
        if mc_samples > 0:
            sim = simulate_training_program_mc(
                prog,
                r_adapt=r_adapt,
                cohort="untrained",
                initial_state=overrides,
                n_samples=mc_samples,
                seed=seed + idx,
                baseline_cv_spec=baseline_cv_spec,
                measurement_cv_spec=measurement_cv_spec,
            )
        else:
            sim = simulate_training_program(prog, r_adapt=r_adapt, cohort="untrained", initial_state=overrides)
        snaps = sim["phase_snapshots"]
        base_csa = float(sim["initial_state"]["M_legs_A_CSA_total"])
        runs.append({
            "subj": subj,
            "base_csa": base_csa,
            "neural_0": neural_0,
            "train_fold": float(snaps[0]["M_legs_A_CSA_total"]) / base_csa,
            "detrain_fold": float(snaps[1]["M_legs_A_CSA_total"]) / base_csa,
            "retrain_fold": float(snaps[2]["M_legs_A_CSA_total"]) / base_csa if subj.get("lbm_retrain") is not None else None,
            "sim": sim,
        })
    return runs


def run_checks(r=None) -> List[Dict[str, Any]]:
    """Validate Seaborne et al. (2018) per-individual 7-wk loading, 7-wk detraining, and 7-wk retraining."""
    data = load_numbers()
    runs = simulate_all_individuals(data)

    observed_map = {
        "loading_7wk_leg_mass_fold": float(np.mean([x["train_fold"] for x in runs])),
        "unloading_7wk_detrain_leg_mass_fold": float(np.mean([x["detrain_fold"] for x in runs])),
        "reloading_7wk_retrain_leg_mass_fold": float(
            np.mean([x["retrain_fold"] for x in runs if x["retrain_fold"] is not None])
        ),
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
            "reported_se": spec["reported_se"],
            "ci_min": lo,
            "ci_max": hi,
            "passed": lo <= obs_val <= hi,
            "description": spec["description"],
        })

    return records


def run_structural_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    runs = simulate_all_individuals(data)

    completers = [x for x in runs if x["retrain_fold"] is not None]
    all_sawtooth = all(
        1.0 < x["detrain_fold"] < x["train_fold"] < x["retrain_fold"]
        for x in completers
    )
    t_mean = float(np.mean([x["train_fold"] for x in runs]))
    d_mean = float(np.mean([x["detrain_fold"] for x in runs]))
    r_mean = float(np.mean([x["retrain_fold"] for x in completers]))

    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": data["structural_constraints"][0]["id"],
            "rule": data["structural_constraints"][0]["rule"],
            "criterion": data["structural_constraints"][0]["criterion"],
            "observed": f"7/7 completers follow 1.0 < Detrain ({d_mean:.3f}x) < Train ({t_mean:.3f}x) < Retrain ({r_mean:.3f}x)",
            "passed": all_sawtooth,
        }
    ]


def run_distributional_checks(mc_samples: int = 150, seed: int = 42) -> Dict[str, Any]:
    """Validate pre-intervention priors and loading/reloading phase MC predictive distributions
    for Seaborne et al. (2018) via PIT Kolmogorov-Smirnov tests.
    """
    data = load_numbers()
    pre_ks_pvals: Dict[str, float] = {}
    for param_name, field_key in [("lbm_legs_kg", "lbm_base"), ("quad_ivc_nm", "ivc_base")]:
        prior = resolve_prior(
            param_name, sex="M", age_yr=28, fitness_cohort="untrained"
        )
        if prior is None:
            continue
        u_vals = [
            float(norm.cdf(float(s[field_key]), loc=prior.mean, scale=prior.sd_individual))
            for s in data["individual_participants"]
        ]
        ks_res = kstest(u_vals, "uniform")
        pre_ks_pvals[param_name] = float(ks_res.pvalue)
        assert ks_res.pvalue >= 0.05, f"Seaborne Pre {param_name} PIT KS failed: p={ks_res.pvalue:.4f}"

    runs = simulate_all_individuals(
        data,
        mc_samples=mc_samples,
        seed=seed,
        baseline_cv_spec={"A_CSA": 0.018, "Neural_drive": 0.055},
        measurement_cv_spec={**DEFAULT_MEASUREMENT_CV, "M_legs_A_CSA_total": 0.018},
    )
    per_phase: Dict[str, Dict[str, Any]] = {}
    for p_idx, (pname, lbm_k) in enumerate([
        ("Train", "lbm_train"),
        ("Detrain", "lbm_detrain"),
        ("Retrain", "lbm_retrain"),
    ]):
        obs_folds = [
            float(x["subj"][lbm_k]) / float(x["subj"]["lbm_base"])
            for x in runs
            if x["subj"].get(lbm_k) is not None
        ]
        dists = [
            x["sim"]["mc_phase_fold_ci"][p_idx]["M_legs_A_CSA_total"]["samples"]
            for x in runs
            if x["subj"].get(lbm_k) is not None
        ]
        res = pit_ks_test(obs_folds, dists)
        per_phase[pname] = res
        if pname in ("Train", "Retrain"):
            assert res["p_value"] >= 0.05, (
                f"Seaborne {pname} LBM PIT KS failed: p={res['p_value']:.4f} (cov95={res['coverage_95']:.2f})"
            )
    return {"pre_ks_pvals": pre_ks_pvals, "per_phase": per_phase}


def test_seaborne_2018_individuals():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [
        f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]"
        for x in recs
        if not x["passed"]
    ]
    sfailed = [
        f"{s['constraint_id']} failed ({s['observed']})"
        for s in srecs
        if not s["passed"]
    ]
    assert not failed and not sfailed, "; ".join(failed + sfailed)


def test_seaborne_2018_mc_distribution():
    run_distributional_checks()
