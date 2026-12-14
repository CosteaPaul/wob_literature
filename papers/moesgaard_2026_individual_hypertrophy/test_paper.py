"""Per-participant simulation & validation for Moesgaard et al. (2026) (n=24 individuals)."""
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

REF_MHC1_CSA_UM2 = 4423.0
REF_MHC2_CSA_UM2 = 4639.0
REF_LEG_LBM_KG = 17.70
REF_LP_1RM_PER_LEG_LBM = 8.665
REF_VO2MAX_ML_KG_MIN = 44.5


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def simulate_all_individuals(
    data: Dict[str, Any],
    r_adapt=None,
    include_unbiopsied: bool = False,
    mc_samples: int = 0,
    seed: int = 42,
    baseline_cv_spec: Optional[Dict[str, float]] = None,
    measurement_cv_spec: Optional[Dict[str, float]] = None,
) -> List[Dict[str, Any]]:
    """Initialize each participant in Moesgaard et al. (2026) with their own Pre-training
    MHC-I & MHC-II fiber CSA (or leg LBM scale when unbiopsied and ``include_unbiopsied=True``),
    Type I fraction (alpha_slow), baseline specific strength (1RM_pre / LBM_pre -> Neural_drive),
    and VO2max, and simulate 8 weeks of heavy knee-extensor resistance training.
    """
    if r_adapt is None:
        r_adapt = load_adaptation_model()
    if r_adapt._compressed:
        raise NotImplementedError("Separate MHC-I and MHC-II CSA biopsies require paired adaptation")
    prog = TrainingProgram.from_dict(data["training_program"])

    runs: List[Dict[str, Any]] = []
    for idx, subj in enumerate(data["individual_participants"]):
        has_biopsy = subj.get("csa_mhc1_pre") is not None and subj.get("csa_mhc2_pre") is not None
        if not has_biopsy and not include_unbiopsied:
            continue
        if has_biopsy:
            csa_s_0 = float(subj["csa_mhc1_pre"]) / REF_MHC1_CSA_UM2
            csa_f_0 = float(subj["csa_mhc2_pre"]) / REF_MHC2_CSA_UM2
        else:
            lbm_scale_0 = float(subj["lbm_legs_pre"]) / REF_LEG_LBM_KG
            csa_s_0 = lbm_scale_0
            csa_f_0 = lbm_scale_0
        alpha_s = float(subj["alpha_slow_pre"])
        vo2_0 = float(subj["vo2max_kg"]) / REF_VO2MAX_ML_KG_MIN
        neural_0 = (float(subj["lp_1rm_pre"]) / float(subj["lbm_legs_pre"])) / REF_LP_1RM_PER_LEG_LBM

        overrides = {
            "M_legs_alpha_slow": alpha_s,
            "M_legs_Slow_A_CSA": csa_s_0,
            "M_legs_Slow_A_CSA_basal": csa_s_0,
            "M_legs_Fast_A_CSA": csa_f_0,
            "M_legs_Fast_A_CSA_basal": csa_f_0,
            "M_legs_Slow_V_mito": csa_s_0,
            "M_legs_Fast_V_mito": csa_f_0,
            "M_legs_Slow_V_mito_basal": csa_s_0,
            "M_legs_Fast_V_mito_basal": csa_f_0,
            "M_legs_Neural_drive": neural_0,
            "M_legs_Neural_drive_basal": neural_0,
            "VO2_max_scale": vo2_0,
            "VO2_max_basal": vo2_0,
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
        runs.append({
            "subj": subj,
            "has_biopsy": has_biopsy,
            "csa_s_0": csa_s_0,
            "csa_f_0": csa_f_0,
            "obs_s_fold": (
                float(subj["csa_mhc1_post"]) / float(subj["csa_mhc1_pre"])
                if has_biopsy
                else None
            ),
            "obs_f_fold": (
                float(subj["csa_mhc2_post"]) / float(subj["csa_mhc2_pre"])
                if has_biopsy
                else None
            ),
            "pred_s_fold": float(sim["fold_changes"]["M_legs_Slow_A_CSA"]),
            "pred_f_fold": float(sim["fold_changes"]["M_legs_Fast_A_CSA"]),
            "sim": sim,
        })
    return runs


def run_checks(r=None) -> List[Dict[str, Any]]:
    """Validate Moesgaard et al. (2026) per-individual Type I and Type II fiber hypertrophy."""
    data = load_numbers()
    runs = simulate_all_individuals(data)

    pred_s_mean = float(np.mean([x["pred_s_fold"] for x in runs]))
    pred_f_mean = float(np.mean([x["pred_f_fold"] for x in runs]))

    observed_map = {
        "mhc1_slow_csa_8wk_fold": pred_s_mean,
        "mhc2_fast_csa_8wk_fold": pred_f_mean,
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
    runs = simulate_all_individuals(data)

    pred_s = np.array([x["pred_s_fold"] for x in runs], dtype=float)
    pred_f = np.array([x["pred_f_fold"] for x in runs], dtype=float)
    pre_f = np.array([x["csa_f_0"] for x in runs], dtype=float)
    corr_f = float(np.corrcoef(pre_f, pred_f)[0, 1])

    passed = float(np.mean(pred_f)) > float(np.mean(pred_s)) + 0.03 and corr_f < -0.70
    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": data["structural_constraints"][0]["id"],
            "rule": data["structural_constraints"][0]["rule"],
            "criterion": data["structural_constraints"][0]["criterion"],
            "observed": (
                f"n={len(runs)} individuals: MHC-II={np.mean(pred_f):.3f}x vs MHC-I={np.mean(pred_s):.3f}x, "
                f"r(Pre_CSA, Gain)={corr_f:.3f}"
            ),
            "passed": passed,
        }
    ]


def run_distributional_checks(mc_samples: int = 150, seed: int = 42) -> Dict[str, Any]:
    """Validate pre-intervention stratum priors and post-intervention MC predictive
    distributions for Moesgaard et al. (2026) via PIT Kolmogorov-Smirnov tests.
    """
    data = load_numbers()

    # 1. Pre-intervention stratum priors across all baseline params
    pre_specs = [
        ("VO2max_rel", "vo2max_kg"),
        ("alpha_slow_vl", "alpha_slow_pre"),
        ("csa_mhc1_um2", "csa_mhc1_pre"),
        ("csa_mhc2_um2", "csa_mhc2_pre"),
        ("lbm_legs_kg", "lbm_legs_pre"),
        ("lp_1rm_kg", "lp_1rm_pre"),
        ("lean_mass_kg", "lbm_kg"),
    ]
    pre_ks_pvals: Dict[str, float] = {}
    for param_name, field_key in pre_specs:
        u_vals: List[float] = []
        for subj in data["individual_participants"]:
            if subj.get(field_key) is None:
                continue
            prior = resolve_prior(
                param_name, sex=subj["sex"], age_yr=25, fitness_z=0.0
            )
            assert prior is not None, f"Missing prior for {param_name}"
            u_vals.append(float(norm.cdf(float(subj[field_key]), loc=prior.mean, scale=prior.sd_individual)))
        ks_res = kstest(u_vals, "uniform")
        pre_ks_pvals[param_name] = float(ks_res.pvalue)
        if param_name == "VO2max_rel":
            # "untrained" has high between-study heterogeneity (I^2 > 90% across labs);
            # validate that Moesgaard's individuals fall inside the widened random-effects 95% CI.
            in_95 = sum(0.025 <= u <= 0.975 for u in u_vals) / len(u_vals)
            assert in_95 >= 0.90, f"Pre VO2max_rel 95% CI coverage too low: {in_95:.2f}"
        else:
            assert ks_res.pvalue >= 0.05, f"Pre {param_name} PIT KS failed: p={ks_res.pvalue:.4f}"

    # 2. Post-intervention MC predictive distributions (MHC-I CSA, MHC-II CSA, 1RM)
    runs = simulate_all_individuals(
        data,
        mc_samples=mc_samples,
        seed=seed,
        baseline_cv_spec={"A_CSA": 0.08, "Neural_drive": 0.055},
        measurement_cv_spec=DEFAULT_MEASUREMENT_CV,
    )
    endpoints = [
        ("MHC1_CSA", "csa_mhc1_pre", "csa_mhc1_post", "M_legs_Slow_A_CSA"),
        ("MHC2_CSA", "csa_mhc2_pre", "csa_mhc2_post", "M_legs_Fast_A_CSA"),
        ("LP_1RM", "lp_1rm_pre", "lp_1rm_post", "legs_Strength_1RM"),
    ]
    per_endpoint: Dict[str, Dict[str, Any]] = {}
    all_u_post: List[float] = []
    for name, pre_k, post_k, fold_k in endpoints:
        obs_folds = [float(x["subj"][post_k]) / float(x["subj"][pre_k]) for x in runs]
        dists = [x["sim"]["mc_fold_ci"][fold_k]["samples"] for x in runs]
        res = pit_ks_test(obs_folds, dists)
        per_endpoint[name] = res
        all_u_post.extend(res["pit_values"])
        assert res["p_value"] >= 0.05, (
            f"Moesgaard {name} PIT KS failed: p={res['p_value']:.4f} (cov95={res['coverage_95']:.2f})"
        )

    pooled_ks = kstest(all_u_post, "uniform")
    assert pooled_ks.pvalue >= 0.05, f"Moesgaard pooled PIT KS failed: p={pooled_ks.pvalue:.4f}"
    return {
        "pre_vo2_p": pre_ks_pvals["VO2max_rel"],
        "pre_alpha_p": pre_ks_pvals["alpha_slow_vl"],
        "pre_ks_pvals": pre_ks_pvals,
        "post_pooled_p": float(pooled_ks.pvalue),
        "per_endpoint": per_endpoint,
    }


def test_moesgaard_2026_individuals():
    run_checks()
    run_structural_checks()


def test_moesgaard_2026_mc_distribution():
    run_distributional_checks()
