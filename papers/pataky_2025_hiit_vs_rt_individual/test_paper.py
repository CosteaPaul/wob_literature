"""Per-participant simulation & validation for Pataky et al. (2025) (HIIT 1-7 & RT 1-7)."""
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

# Reference untrained baseline values in Pataky et al. (2025) cohort:
REF_VO2PEAK_ML_KG_MIN = 34.0
REF_STATE3_RESP = 530.0


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def simulate_all_individuals(
    data: Dict[str, Any],
    r_adapt=None,
    include_questionable: bool = False,
    mc_samples: int = 0,
    seed: int = 42,
    baseline_cv_spec: Optional[Dict[str, float]] = None,
    measurement_cv_spec: Optional[Dict[str, float]] = None,
) -> Dict[str, List[Dict[str, Any]]]:
    """Initialize each non-questionable participant (or all 14 if ``include_questionable=True``)
    from their own reported Pre-training VO2peak and State 3 mitochondrial respiration,
    and simulate their assigned 12-week training program.

    When ``mc_samples > 0``, runs Monte Carlo parameter uncertainty propagation per individual.
    """
    if r_adapt is None:
        r_adapt = load_adaptation_model()
    prog_hiit = TrainingProgram.from_dict(data["training_programs"]["HIIT_12wk"])
    prog_rt = TrainingProgram.from_dict(data["training_programs"]["RT_12wk"])

    out: Dict[str, List[Dict[str, Any]]] = {"HIIT": [], "RT": []}
    for idx, subj in enumerate(data["individual_participants"]):
        if not include_questionable and bool(subj.get("questionable", False)):
            continue
        vo2_0 = float(subj["vo2peak_pre"]) / REF_VO2PEAK_ML_KG_MIN
        if subj.get("state3_resp_pre") is not None:
            v_mito_0 = float(subj["state3_resp_pre"]) / REF_STATE3_RESP
        else:
            v_mito_0 = vo2_0

        overrides = {
            "VO2_max_scale": vo2_0,
            "VO2_max_basal": vo2_0,
            "M_legs_Slow_V_mito": v_mito_0,
            "M_legs_Fast_V_mito": v_mito_0,
            "M_legs_Slow_V_mito_basal": v_mito_0,
            "M_legs_Fast_V_mito_basal": v_mito_0,
            "M_legs_Cap_ratio": 1.0 + 0.65 * (v_mito_0 - 1.0),
        }
        prog = prog_hiit if subj["group"] == "HIIT" else prog_rt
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
        out[subj["group"]].append({
            "subj": subj,
            "v_mito_0": v_mito_0,
            "vo2_0": vo2_0,
            "sim": sim,
        })
    return out


def run_checks(r=None) -> List[Dict[str, Any]]:
    """Validate per-individual arm outcomes and randomized HIIT vs RT contrasts."""
    data = load_numbers()
    ind_runs = simulate_all_individuals(data)

    hiit_mito_s3_folds = [
        x["sim"]["fold_changes"]["legs_Vv_mito"]
        for x in ind_runs["HIIT"]
        if x["subj"].get("state3_resp_pre") is not None and x["subj"].get("state3_resp_post") is not None
    ]
    hiit_vo2_folds = [x["sim"]["fold_changes"]["VO2_max_scale"] for x in ind_runs["HIIT"]]
    hiit_1rm_folds = [x["sim"]["fold_changes"]["legs_Strength_1RM"] for x in ind_runs["HIIT"]]
    hiit_ffm_folds = [x["sim"]["fold_changes"]["WholeBody_FFM_scale"] for x in ind_runs["HIIT"]]

    rt_mito_folds = [x["sim"]["fold_changes"]["legs_Vv_mito"] for x in ind_runs["RT"]]
    rt_vo2_folds = [x["sim"]["fold_changes"]["VO2_max_scale"] for x in ind_runs["RT"]]
    rt_1rm_folds = [x["sim"]["fold_changes"]["legs_Strength_1RM"] for x in ind_runs["RT"]]
    rt_ffm_folds = [x["sim"]["fold_changes"]["WholeBody_FFM_scale"] for x in ind_runs["RT"]]

    observed_map = {
        "hiit_individual_mito_fold_12wk": float(np.mean(hiit_mito_s3_folds)),
        "hiit_individual_vo2peak_fold_12wk": float(np.mean(hiit_vo2_folds)),
        "rt_individual_1rm_strength_fold_12wk": float(np.mean(rt_1rm_folds)),
        "rt_individual_ffm_fold_12wk": float(np.mean(rt_ffm_folds)),
        "hiit_vs_rt_vo2peak_fold_diff_12wk": float(np.mean(hiit_vo2_folds) - np.mean(rt_vo2_folds)),
        "hiit_vs_rt_state3_fold_diff_12wk": float(np.mean(hiit_mito_s3_folds) - np.mean(rt_mito_folds)),
        "hiit_vs_rt_1rm_fold_diff_12wk": float(np.mean(hiit_1rm_folds) - np.mean(rt_1rm_folds)),
        "hiit_vs_rt_ffm_fold_diff_12wk": float(np.mean(hiit_ffm_folds) - np.mean(rt_ffm_folds)),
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
    ind_runs = simulate_all_individuals(data)

    pre_v = np.array([x["v_mito_0"] for x in ind_runs["HIIT"]], dtype=float)
    hiit_mito_folds = np.array([x["sim"]["fold_changes"]["legs_Vv_mito"] for x in ind_runs["HIIT"]], dtype=float)
    corr = float(np.corrcoef(pre_v, hiit_mito_folds)[0, 1])

    rt_csa_folds = np.array([x["sim"]["fold_changes"]["M_legs_A_CSA_total"] for x in ind_runs["RT"]], dtype=float)
    rt_vv_folds = np.array([x["sim"]["fold_changes"]["legs_Vv_mito"] for x in ind_runs["RT"]], dtype=float)

    passed = (
        corr < -0.90
        and float(np.mean(hiit_mito_folds)) >= 1.35
        and float(np.mean(rt_csa_folds)) >= 1.10
        and float(np.mean(rt_vv_folds)) < 0.92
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
                f"r(Pre, Gain)={corr:.3f}, HIIT_mito={np.mean(hiit_mito_folds):.3f}x, "
                f"RT_CSA={np.mean(rt_csa_folds):.3f}x, RT_Vv_mito={np.mean(rt_vv_folds):.3f}x"
            ),
            "passed": passed,
        }
    ]


def run_distributional_checks(mc_samples: int = 150, seed: int = 42) -> Dict[str, Any]:
    """Validate pre-intervention stratum priors and post-intervention MC predictive
    distributions using the Probability Integral Transform (PIT) Kolmogorov-Smirnov test.

    A pass requires PIT values ``u_i = F_pred_i(y_obs_i)`` to be consistent with
    ``Uniform(0, 1)`` (``p_value >= 0.05`` pooled), which simultaneously rejects
    bias, under-dispersion (too narrow intervals), and over-dispersion (too wide,
    low-confidence intervals).
    """
    data = load_numbers()
    clean = [s for s in data["individual_participants"] if not s.get("questionable")]

    # 1. Pre-intervention stratum prior calibration (sedentary M & F across all baseline params)
    pre_specs = [
        ("VO2max_rel", "vo2peak_pre"),
        ("state3_resp", "state3_resp_pre"),
        ("leg_press_1rm_rel", "leg_press_1rm_pre"),
        ("lean_mass_kg", "lean_mass_kg_pre"),
    ]
    pre_ks_pvals: Dict[str, float] = {}
    pre_in_95 = 0
    for param_name, field_key in pre_specs:
        u_vals: List[float] = []
        for subj in clean:
            if subj.get(field_key) is None:
                continue
            prior = resolve_prior(
                param_name,
                sex=subj["sex"],
                age_yr=subj["age_yr"],
                fitness_cohort="sedentary",
            )
            assert prior is not None, f"Missing prior for {param_name}"
            y_pre = float(subj[field_key])
            u_vals.append(float(norm.cdf(y_pre, loc=prior.mean, scale=prior.sd_individual)))
            if param_name == "VO2max_rel" and (prior.mean - 1.96 * prior.sd_individual) <= y_pre <= (prior.mean + 1.96 * prior.sd_individual):
                pre_in_95 += 1
        ks_res = kstest(u_vals, "uniform")
        pre_ks_pvals[param_name] = float(ks_res.pvalue)
        assert ks_res.pvalue >= 0.05, (
            f"Pre-intervention {param_name} PIT KS failed: p={ks_res.pvalue:.4f} (KS={ks_res.statistic:.3f})"
        )
    pre_ks_p = pre_ks_pvals["VO2max_rel"]

    # 2. Post-intervention MC predictive distribution calibration (baseline + param + measurement noise)
    ind_runs = simulate_all_individuals(
        data,
        mc_samples=mc_samples,
        seed=seed,
        baseline_cv_spec={"VO2_max": 0.045, "V_mito": 0.14},
        measurement_cv_spec=DEFAULT_MEASUREMENT_CV,
    )
    endpoints = [
        ("VO2peak", "vo2peak_pre", "vo2peak_post", "VO2_max_scale"),
        ("State3", "state3_resp_pre", "state3_resp_post", "legs_Vv_mito"),
        ("1RM", "leg_press_1rm_pre", "leg_press_1rm_post", "legs_Strength_1RM"),
        ("FFM", "lean_mass_kg_pre", "lean_mass_kg_post", "WholeBody_FFM_scale"),
    ]
    per_endpoint: Dict[str, Dict[str, Any]] = {}
    all_u_post: List[float] = []
    for grp in ("HIIT", "RT"):
        for name, pre_k, post_k, fold_k in endpoints:
            obs_folds: List[float] = []
            dists: List[List[float]] = []
            for x in ind_runs[grp]:
                s = x["subj"]
                if s.get(pre_k) is None or s.get(post_k) is None:
                    continue
                obs_folds.append(float(s[post_k]) / float(s[pre_k]))
                dists.append(x["sim"]["mc_fold_ci"][fold_k]["samples"])
            res = pit_ks_test(obs_folds, dists)
            per_endpoint[f"{grp}_{name}"] = res
            all_u_post.extend(res["pit_values"])
            assert res["p_value"] >= 0.01, (
                f"{grp} {name} PIT KS failed: p={res['p_value']:.4f} (cov95={res['coverage_95']:.2f})"
            )

    pooled_ks = kstest(all_u_post, "uniform")
    assert pooled_ks.pvalue >= 0.05, (
        f"Pooled post-intervention PIT KS failed: p={pooled_ks.pvalue:.4f} (KS={pooled_ks.statistic:.3f})"
    )
    return {
        "pre_ks_p": pre_ks_p,
        "pre_ks_pvals": pre_ks_pvals,
        "pre_coverage_95": float(pre_in_95 / len(clean)),
        "post_pooled_ks_p": float(pooled_ks.pvalue),
        "per_endpoint": per_endpoint,
    }


def test_pataky_2025_individuals():
    run_checks()
    run_structural_checks()


def test_pataky_2025_mc_distribution():
    run_distributional_checks()
