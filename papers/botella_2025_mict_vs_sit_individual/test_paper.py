"""Per-participant TEM MitoVD (%) simulation & group-level performance validation for Botella et al. (2025)."""
from pathlib import Path
from typing import Any, Dict, List, Optional
import numpy as np
from scipy.stats import kstest, norm
import yaml

from wob_physio.model import load_adaptation_model, muscle_pools
from wob_physio.priors import resolve_prior
from wob_physio.training import (
    DEFAULT_MEASUREMENT_CV,
    TrainingProgram,
    pit_ks_test,
    simulate_training_program,
    simulate_training_program_mc,
)

HERE = Path(__file__).resolve().parent

# Reference baseline values in Botella et al. (2025) Table 1 (recreationally active men, VO2max ~52 mL/kg/min):
REF_MITOVD_PCT = 5.30
BASE_ACTIVE_SCALE = 1.15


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
) -> Dict[str, List[Dict[str, Any]]]:
    """Initialize each of the 22 TEM-biopsied participants (MICT 01-10, SIT 01-12) from their
    own reported Pre-training TEM Mitochondrial Volume Density (MitoVD %) and simulate their
    assigned 8-week MICT or SIT program.
    """
    if r_adapt is None:
        r_adapt = load_adaptation_model()
    prog_mict = TrainingProgram.from_dict(data["training_programs"]["MICT_8wk"])
    prog_sit = TrainingProgram.from_dict(data["training_programs"]["SIT_8wk"])

    out: Dict[str, List[Dict[str, Any]]] = {"MICT": [], "SIT": []}
    for idx, subj in enumerate(data["individual_participants"]):
        rel_mito_0 = float(subj["mitovd_pre"]) / REF_MITOVD_PCT
        v_mito_0 = rel_mito_0 * BASE_ACTIVE_SCALE
        overrides = {
            "VO2_max_scale": BASE_ACTIVE_SCALE,
            "VO2_max_basal": BASE_ACTIVE_SCALE,
            **{f"M_legs_{p}_V_mito{s}": v_mito_0 for p in muscle_pools(r_adapt._compressed) for s in ("", "_basal")},
            "M_legs_Cap_ratio": 1.10 + 0.45 * (rel_mito_0 - 1.0),
        }
        prog = prog_mict if subj["group"] == "MICT" else prog_sit
        if mc_samples > 0:
            sim = simulate_training_program_mc(
                prog,
                r_adapt=r_adapt,
                cohort="recreationally_active",
                initial_state=overrides,
                n_samples=mc_samples,
                seed=seed + idx,
                baseline_cv_spec=baseline_cv_spec,
                measurement_cv_spec=measurement_cv_spec,
            )
        else:
            sim = simulate_training_program(
                prog,
                r_adapt=r_adapt,
                cohort="recreationally_active",
                initial_state=overrides,
            )
        out[subj["group"]].append({
            "subj": subj,
            "v_mito_0": v_mito_0,
            "sim": sim,
        })
    return out


def simulate_group_baselines(
    data: Dict[str, Any],
    r_adapt=None,
    mc_samples: int = 0,
    seed: int = 100,
) -> Dict[str, Dict[str, Any]]:
    """Simulate group-mean MICT and SIT baseline cohorts for comparing against unlinked
    group-level performance outcomes (20-km TT, 4-km TT, Wmax, VO2max).
    """
    if r_adapt is None:
        r_adapt = load_adaptation_model()
    prog_mict = TrainingProgram.from_dict(data["training_programs"]["MICT_8wk"])
    prog_sit = TrainingProgram.from_dict(data["training_programs"]["SIT_8wk"])
    overrides = {
        "VO2_max_scale": BASE_ACTIVE_SCALE,
        "VO2_max_basal": BASE_ACTIVE_SCALE,
        **{f"M_legs_{p}_V_mito{s}": BASE_ACTIVE_SCALE for p in muscle_pools(r_adapt._compressed) for s in ("", "_basal")},
        "M_legs_Cap_ratio": 1.10,
    }
    if mc_samples > 0:
        sim_mict = simulate_training_program_mc(
            prog_mict, r_adapt=r_adapt, cohort="recreationally_active", initial_state=overrides, n_samples=mc_samples, seed=seed
        )
        sim_sit = simulate_training_program_mc(
            prog_sit, r_adapt=r_adapt, cohort="recreationally_active", initial_state=overrides, n_samples=mc_samples, seed=seed + 1
        )
    else:
        sim_mict = simulate_training_program(prog_mict, r_adapt=r_adapt, cohort="recreationally_active", initial_state=overrides)
        sim_sit = simulate_training_program(prog_sit, r_adapt=r_adapt, cohort="recreationally_active", initial_state=overrides)
    return {"MICT": sim_mict, "SIT": sim_sit}


def run_checks(r=None) -> List[Dict[str, Any]]:
    """Validate per-individual TEM MitoVD (%) simulations and group-level 20-km TT performance."""
    data = load_numbers()
    ind_runs = simulate_all_individuals(data)
    grp_runs = simulate_group_baselines(data)

    mict_mito_folds = [x["sim"]["fold_changes"]["legs_Vv_mito"] for x in ind_runs["MICT"]]
    sit_mito_folds = [x["sim"]["fold_changes"]["legs_Vv_mito"] for x in ind_runs["SIT"]]

    mict_tt20k = float(grp_runs["MICT"]["fold_changes"]["Maintained_Power_scale"])
    sit_tt20k = float(grp_runs["SIT"]["fold_changes"]["Maintained_Power_scale"])
    mict_vo2 = float(grp_runs["MICT"]["fold_changes"]["VO2_max_scale"])
    sit_vo2 = float(grp_runs["SIT"]["fold_changes"]["VO2_max_scale"])

    observed_map = {
        "mict_individual_mitovd_fold_8wk": float(np.mean(mict_mito_folds)),
        "sit_individual_mitovd_fold_8wk": float(np.mean(sit_mito_folds)),
        "mict_group_20km_tt_power_fold_8wk": mict_tt20k,
        "sit_group_20km_tt_power_fold_8wk": sit_tt20k,
        "mict_vs_sit_20km_tt_power_fold_diff_8wk": mict_tt20k - sit_tt20k,
        "mict_group_vo2max_fold_8wk": mict_vo2,
        "sit_group_vo2max_fold_8wk": sit_vo2,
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
    model = load_adaptation_model(compressed=r is None or r._compressed)
    ind_runs = simulate_all_individuals(data, r_adapt=model)

    mict_vv = float(np.mean([x["sim"]["fold_changes"]["legs_Vv_mito"] for x in ind_runs["MICT"]]))
    sit_vv = float(np.mean([x["sim"]["fold_changes"]["legs_Vv_mito"] for x in ind_runs["SIT"]]))
    folds = ind_runs["SIT"]
    passed = False
    contrast = "SIT fibre contrast unavailable in whole-muscle model"
    if not model._compressed:
        sit_slow = float(np.mean([x["sim"]["fold_changes"]["M_legs_Slow_V_mito"] for x in folds]))
        sit_fast = float(np.mean([x["sim"]["fold_changes"]["M_legs_Fast_V_mito"] for x in folds]))
        contrast = f"SIT Fast_V_mito={sit_fast:.3f}x vs Slow_V_mito={sit_slow:.3f}x"
        passed = (mict_vv > sit_vv + 0.06) and (sit_fast > sit_slow + 0.04)
    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": data["structural_constraints"][0]["id"],
            "rule": data["structural_constraints"][0]["rule"],
            "criterion": data["structural_constraints"][0]["criterion"],
            "observed": (
                f"MICT Vv_mito={mict_vv:.3f}x vs SIT Vv_mito={sit_vv:.3f}x; "
                f"{contrast}"
            ),
            "passed": passed,
        }
    ]


def run_distributional_checks(mc_samples: int = 150, seed: int = 42) -> Dict[str, Any]:
    """Validate pre-intervention MitoVD prior and post-intervention MC predictive
    distributions for Botella et al. (2025) MICT (n=10) and SIT (n=12) via PIT KS tests.
    """
    data = load_numbers()
    p_mito = resolve_prior(
        "mitovd_pct", sex="M", age_yr=25, fitness_z=1.0
    )
    assert p_mito is not None
    u_pre_mito = [
        float(norm.cdf(float(s["mitovd_pre"]), loc=p_mito.mean, scale=p_mito.sd_individual))
        for s in data["individual_participants"]
    ]
    pre_mito_ks = kstest(u_pre_mito, "uniform")
    assert pre_mito_ks.pvalue >= 0.05, f"Botella Pre mitovd_pct PIT KS failed: p={pre_mito_ks.pvalue:.4f}"

    ind_runs = simulate_all_individuals(
        data,
        mc_samples=mc_samples,
        seed=seed,
        baseline_cv_spec={"V_mito": 0.14},
        measurement_cv_spec=DEFAULT_MEASUREMENT_CV,
    )
    per_group: Dict[str, Dict[str, Any]] = {}
    all_u: List[float] = []
    for grp in ("MICT", "SIT"):
        obs_folds = [
            float(x["subj"]["mitovd_post"]) / float(x["subj"]["mitovd_pre"])
            for x in ind_runs[grp]
        ]
        dists = [x["sim"]["mc_fold_ci"]["legs_Vv_mito"]["samples"] for x in ind_runs[grp]]
        res = pit_ks_test(obs_folds, dists)
        per_group[grp] = res
        all_u.extend(res["pit_values"])
        assert res["p_value"] >= 0.05, (
            f"Botella {grp} MitoVD PIT KS failed: p={res['p_value']:.4f} (cov95={res['coverage_95']:.2f})"
        )

    pooled_ks = kstest(all_u, "uniform")
    assert pooled_ks.pvalue >= 0.05, f"Botella pooled PIT KS failed: p={pooled_ks.pvalue:.4f}"
    return {
        "pre_mitovd_p": float(pre_mito_ks.pvalue),
        "post_pooled_p": float(pooled_ks.pvalue),
        "per_group": per_group,
    }


def test_botella_2025_individuals():
    run_checks()
    run_structural_checks()


def test_botella_2025_mc_distribution():
    run_distributional_checks()
