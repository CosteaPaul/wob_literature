"""Validation tests for Scribbans et al. (2014, PLoS One, PMID 24901767 / PMC4047011)."""
from pathlib import Path
from typing import Any, Dict, List
import yaml

from wob_physio.model import load_adaptation_model
from wob_physio.priors import resolve_prior
from wob_physio.training import (
    TrainingProgram,
    simulate_training_program,
    simulate_training_program_mc,
)

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def _run_arms(data: Dict[str, Any]) -> Dict[str, Any]:
    cohort_cfg = data.get("cohort_baseline", {})
    cohort = cohort_cfg.get("category", "recreationally_active")
    overrides = cohort_cfg.get("overrides") or None
    r_adapt = load_adaptation_model()
    out: Dict[str, Any] = {}
    for arm_key in ("END_6wk", "LV_HIT_6wk"):
        prog = TrainingProgram.from_dict(data["training_programs"][arm_key])
        out[arm_key] = simulate_training_program(
            prog,
            r_adapt=r_adapt,
            cohort=cohort,
            initial_state=overrides,
        )
    return out


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    first = data["observations"][0]
    st = first["stratum"]
    age_rng = st.get("age_range") or [18, 30]
    age_mid = 0.5 * (float(age_rng[0]) + float(age_rng[1]))
    prior = resolve_prior(
        "VO2max_rel",
        sex=st.get("sex", "all"),
        age_yr=age_mid,
        fitness_cohort=st.get("fitness_cohort", "all"),
    )
    assert prior is not None

    arms = _run_arms(data)
    end_vo2 = float(arms["END_6wk"]["fold_changes"]["VO2_max_scale"])
    hit_vo2 = float(arms["LV_HIT_6wk"]["fold_changes"]["VO2_max_scale"])

    observed_map = {
        "vo2max_rel_stratum_prior": float(prior.mean),
        "end_6wk_vo2peak_fold": end_vo2,
        "lvhit_6wk_vo2peak_fold": hit_vo2,
        "lvhit_minus_end_vo2peak_fold": hit_vo2 - end_vo2,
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
    arms = _run_arms(data)
    hit = arms["LV_HIT_6wk"]
    hit_vo2 = float(hit["fold_changes"]["VO2_max_scale"])
    hit_mito = float(hit["final_state"]["legs_Vv_mito"]) / float(hit["initial_state"]["legs_Vv_mito"])
    hit_cap = float(hit["final_state"]["M_legs_Cap_ratio"]) / float(hit["initial_state"]["M_legs_Cap_ratio"])
    passed = (hit_vo2 > 1.05) and (hit_mito > 1.02) and (hit_cap > 1.02)
    sc = data["structural_constraints"][0]
    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": sc["id"],
            "rule": sc["rule"],
            "criterion": sc["criterion"],
            "observed": (
                f"LVHIT_VO2_fold={hit_vo2:.4f}, "
                f"LVHIT_legs_Vv_mito_fold={hit_mito:.4f}, "
                f"LVHIT_legs_Cap_fold={hit_cap:.4f}"
            ),
            "passed": passed,
        }
    ]


def run_distributional_checks(mc_samples: int = 100, seed: int = 42) -> Dict[str, Any]:
    """Check Monte Carlo 95% predictive intervals for END and LV-HIT VO2peak fold changes.

    Scribbans et al. (2014) report cross-sectional Pre/Mid/Post SDs in Table 3 and group
    mean percent changes (+15.5% END, +13.9% LV-HIT) in Results text, without within-subject
    change SDs. Rather than fabricating a change SD, this check verifies whether each arm's
    95% MC predictive interval covers the empirical Table 3 ratio of means (1.147x END,
    1.137x LV-HIT).
    """
    data = load_numbers()
    cohort_cfg = data.get("cohort_baseline", {})
    cohort = cohort_cfg.get("category", "recreationally_active")
    overrides = cohort_cfg.get("overrides") or None
    meas_cv = {"VO2_max_scale": 0.025}

    arm_stats: Dict[str, Dict[str, Any]] = {}
    all_ok = True
    for arm_key, param_key, arm_seed in (
        ("END_6wk", "end_6wk_vo2peak_fold", seed),
        ("LV_HIT_6wk", "lvhit_6wk_vo2peak_fold", seed + 1),
    ):
        prog = TrainingProgram.from_dict(data["training_programs"][arm_key])
        res = simulate_training_program_mc(
            prog,
            cohort=cohort,
            initial_state=overrides,
            n_samples=mc_samples,
            seed=arm_seed,
            measurement_cv_spec=meas_cv,
        )
        ci = res["mc_fold_ci"]["VO2_max_scale"]
        emp_mean = float(data["parameters"][param_key]["reported_value"])
        arm_ok = float(ci["ci95_lo"]) <= emp_mean <= float(ci["ci95_hi"])
        all_ok = all_ok and arm_ok
        arm_stats[arm_key] = {
            "mc_mean": float(ci["mean"]),
            "mc_ci95_lo": float(ci["ci95_lo"]),
            "mc_ci95_hi": float(ci["ci95_hi"]),
            "emp_mean": emp_mean,
            "passed": arm_ok,
        }

    return {
        "paper_id": data["paper_id"],
        "arms": arm_stats,
        "passed": all_ok,
    }


def test_scribbans_2014_recreational_lvhit():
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
