"""Population VO2max_rel prior validation for jin_2025_welltrained_runners."""
from pathlib import Path
from typing import Any, Dict, List
import yaml

from utils.model import load_adaptation_model
from utils.priors import resolve_prior
from utils.training import TrainingProgram, simulate_training_program

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    records: List[Dict[str, Any]] = []
    for pkey, spec in data["parameters"].items():
        if pkey != "vo2max_rel_stratum_prior":
            continue
        first = data["observations"][0]
        st = first["stratum"]
        age_rng = st.get("age_range") or [20, 35]
        age_mid = 0.5 * (float(age_rng[0]) + float(age_rng[1]))
        prior = resolve_prior(
            "VO2max_rel",
            sex=st.get("sex", "all"),
            age_yr=age_mid,
            fitness_cohort=st.get("fitness_cohort", "all"),
        )
        assert prior is not None
        lo, hi = float(spec["confidence_interval"][0]), float(spec["confidence_interval"][1])
        passed = lo <= prior.mean <= hi
        assert passed, f"{pkey}: pooled mean {prior.mean:.2f} outside [{lo}, {hi}]"
        records.append({
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "param_key": pkey,
            "model_param": spec["model_params"][0],
            "model_value": float(prior.mean),
            "unit": spec["unit"],
            "reported_value": spec["reported_value"],
            "reported_se": spec["reported_se"],
            "ci_min": lo,
            "ci_max": hi,
            "passed": passed,
            "description": spec["description"],
        })
    return records


def run_intervention_checks() -> List[Dict[str, Any]]:
    data = load_numbers()
    r_adapt = load_adaptation_model()
    p_it = TrainingProgram.from_dict(data["training_programs"]["IT_6wk"])
    p_ct = TrainingProgram.from_dict(data["training_programs"]["CT_6wk"])
    # Runners start at VO2max = 67.4 mL/kg/min (~1.55x untrained)
    init = {"VO2_max_scale": 1.55, "VO2_max_basal": 1.55}
    s_it = simulate_training_program(p_it, r_adapt=r_adapt, cohort="trained", initial_state=init)
    s_ct = simulate_training_program(p_ct, r_adapt=r_adapt, cohort="trained", initial_state=init)

    obs_map = {
        "it_6wk_vo2max_fold": float(s_it["fold_changes"]["VO2_max_scale"]),
        "ct_6wk_vo2max_fold": float(s_ct["fold_changes"]["VO2_max_scale"]),
    }
    recs = []
    for pkey, val in obs_map.items():
        spec = data["parameters"][pkey]
        lo, hi = float(spec["confidence_interval"][0]), float(spec["confidence_interval"][1])
        passed = lo <= val <= hi
        assert passed, f"{pkey}={val:.4f} outside [{lo}, {hi}]"
        recs.append({"param_key": pkey, "model_value": val, "ci": [lo, hi], "passed": passed})
    return recs


def test_jin_2025_welltrained_runners_prior():
    run_checks()


def test_jin_2025_training_intervention():
    run_intervention_checks()
