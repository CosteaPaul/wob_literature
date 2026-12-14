"""Self-contained trained-subject sprint vs continuous adaptation tests for Gunnarsson et al. (2019)."""
from pathlib import Path
from typing import Any, Dict, List
import yaml

from wob_physio.training import (
    MODALITY_SHARES,
    TrainingProgram,
    apply_adaptation_to_metabolic_model,
    simulate_training_program,
    simulate_training_program_mc,
)

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def _simulate_arms(data: Dict[str, Any]):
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
    return res_c, res_cs


def _first_session_pcr(r, state, protocol, with_sprints):
    model = apply_adaptation_to_metabolic_model(state, r)
    model["GlobalPower"] = 0.0
    model["UseSegmentPowers"] = 1.0
    p = protocol
    duration = p["period_s"] * p["repeats"]
    steps = [(p["continuous_w"], duration)]
    if with_sprints:
        # Figure 1B: the sixth sprint ends at biopsy; only five reduced-power spans.
        sprint_time = p["sprint_s"] * p["repeats"]
        reduced_time = p["reduced_s"] * (p["repeats"] - 1)
        base_w = (duration * p["sprint_arm_mean_w"] - sprint_time * p["sprint_w"]
                  - reduced_time * p["reduced_w"]) / (duration - sprint_time - reduced_time)
        steps = []
        for i in range(p["repeats"]):
            base_s = p["period_s"] - p["sprint_s"]
            if i:
                steps.append((p["reduced_w"], p["reduced_s"]))
                base_s -= p["reduced_s"]
            steps.extend([(base_w, base_s), (p["sprint_w"], p["sprint_s"])])
    t = 0.0
    for watts, seconds in steps:
        for seg, share in MODALITY_SHARES["cycling"].items():
            model[f"P_{seg}"] = watts * share
        end = t + seconds / 60
        model.simulate(t, end, 2)
        t = end
    return float(model["M_legs_PCr_total"]) * p["cell_water_l_per_kg_dry"]


def run_checks(r=None) -> List[Dict[str, Any]]:
    """Validate Gunnarsson et al. (2019) C vs C+S 8-wk intervention in already-active men."""
    data = load_numbers()
    res_c, res_cs = _simulate_arms(data)

    observed_map = {
        "continuous_first_end_pcr": _first_session_pcr(r, res_c["initial_state"], data["acute_first_session"], False),
        "sprint_first_end_pcr": _first_session_pcr(r, res_cs["initial_state"], data["acute_first_session"], True),
        "continuous_mod_vl_mito_8wk_fold": float(res_c["fold_changes"]["legs_Vv_mito"]),
        "sprint_included_vl_cs_activity_8wk_fold": float(res_cs["fold_changes"]["legs_Vv_mito"]),
        "sprint_included_type2_fast_mito_8wk_fold": res_cs["fold_changes"].get("M_legs_Fast_V_mito_norm"),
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
            "passed": obs_val is not None and lo <= obs_val <= hi,
            "description": spec["description"],
        })

    return records


def run_structural_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    res_c, res_cs = _simulate_arms(data)
    c_fast = res_c["fold_changes"].get("M_legs_Fast_V_mito_norm")
    cs_fast = res_cs["fold_changes"].get("M_legs_Fast_V_mito_norm")
    c_vv = float(res_c["fold_changes"]["legs_Vv_mito"])
    cs_vv = float(res_cs["fold_changes"]["legs_Vv_mito"])
    passed = (
        cs_fast is not None and c_fast is not None and (cs_fast >= 1.09)
        and (c_fast <= 1.02)
        and (cs_fast > c_fast + 0.10)
        and (cs_vv > c_vv)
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
                f"Group C Fast={c_fast:.3f}x, Vv_mito={c_vv:.3f}x; "
                f"Group C+S Fast={cs_fast:.3f}x (+{(cs_fast - 1) * 100:.1f}%), Vv_mito={cs_vv:.3f}x"
            ) if c_fast is not None and cs_fast is not None else (
                f"C and C+S Vv_mito: {c_vv:.3f}x and {cs_vv:.3f}x; Type II unavailable"
            ),
            "passed": passed,
        }
    ]


def run_distributional_checks(mc_samples: int = 100, seed: int = 42) -> Dict[str, Any]:
    """Check Monte Carlo 95% predictive intervals for Group C and Group C+S.

    Gunnarsson et al. (2019) do not report within-subject change SDs for whole-muscle CS
    activity (Table 5 reports cross-sectional Pre/Post SDs only), whole-muscle COX IV/CS
    protein (Fig. 4), single-fiber Type II CS protein (Abstract reports +9 to +17% range),
    or post-training VO2max (Fig. 1B). Rather than fabricating a change SD, this check
    verifies that the model's 95% MC predictive intervals cover the reported whole-muscle
    CS activity mean ratios (0.946x in C, 1.024x in C+S) and the full reported Type II CS
    protein range ([1.09, 1.17] in C+S).
    """
    data = load_numbers()
    cohort_cfg = data.get("cohort_baseline", {})
    cat = cohort_cfg.get("category", "recreationally_active")
    ovr = cohort_cfg.get("overrides") or None
    meas_cv = {"legs_Vv_mito": 0.08, "M_legs_Fast_V_mito_norm": 0.08}

    res_c = simulate_training_program_mc(
        TrainingProgram.from_dict(data["training_programs"]["group_C_continuous"]),
        cohort=cat,
        initial_state=ovr,
        n_samples=mc_samples,
        seed=seed,
        measurement_cv_spec=meas_cv,
    )
    res_cs = simulate_training_program_mc(
        TrainingProgram.from_dict(data["training_programs"]["group_CS_sprints"]),
        cohort=cat,
        initial_state=ovr,
        n_samples=mc_samples,
        seed=seed + 1,
        measurement_cv_spec=meas_cv,
    )

    c_vv_ci = res_c["mc_fold_ci"]["legs_Vv_mito"]
    cs_vv_ci = res_cs["mc_fold_ci"]["legs_Vv_mito"]
    cs_fast_ci = res_cs["mc_fold_ci"].get("M_legs_Fast_V_mito_norm")

    c_emp = float(data["parameters"]["continuous_mod_vl_mito_8wk_fold"]["reported_value"])
    cs_emp = float(data["parameters"]["sprint_included_vl_cs_activity_8wk_fold"]["reported_value"])
    fast_lo, fast_hi = [
        float(x) for x in data["parameters"]["sprint_included_type2_fast_mito_8wk_fold"]["confidence_interval"]
    ]

    c_ok = float(c_vv_ci["ci95_lo"]) <= c_emp <= float(c_vv_ci["ci95_hi"])
    cs_ok = float(cs_vv_ci["ci95_lo"]) <= cs_emp <= float(cs_vv_ci["ci95_hi"])
    fast_ok = cs_fast_ci is not None and float(cs_fast_ci["ci95_lo"]) <= fast_lo and fast_hi <= float(cs_fast_ci["ci95_hi"])

    return {
        "paper_id": data["paper_id"],
        "arms": {
            "group_C_legs_Vv_mito": {
                "mc_mean": float(c_vv_ci["mean"]),
                "mc_ci95_lo": float(c_vv_ci["ci95_lo"]),
                "mc_ci95_hi": float(c_vv_ci["ci95_hi"]),
                "emp_mean": c_emp,
                "passed": c_ok,
            },
            "group_CS_legs_Vv_mito": {
                "mc_mean": float(cs_vv_ci["mean"]),
                "mc_ci95_lo": float(cs_vv_ci["ci95_lo"]),
                "mc_ci95_hi": float(cs_vv_ci["ci95_hi"]),
                "emp_mean": cs_emp,
                "passed": cs_ok,
            },
            "group_CS_Fast_V_mito": {
                "mc_mean": float(cs_fast_ci["mean"]),
                "mc_ci95_lo": float(cs_fast_ci["ci95_lo"]),
                "mc_ci95_hi": float(cs_fast_ci["ci95_hi"]),
                "emp_range": [fast_lo, fast_hi],
                "passed": fast_ok,
            } if cs_fast_ci is not None else {"passed": False, "reason": "No Type II trajectory"},
        },
        "note": (
            "No within-subject change SD is reported for CS/COX4/VO2max in Gunnarsson et al. (2019); "
            "checked MC 95% PI coverage of reported Table 5 mean ratios and Abstract Type II CS range."
        ),
        "passed": bool(c_ok and cs_ok and fast_ok),
    }


def test_gunnarsson_2019():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [
        f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]"
        for x in recs
        if not x["passed"]
    ]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)
