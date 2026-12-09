"""Population VO2max_rel prior validation for scribbans_2014_recreational_lvhit."""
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
    p_end = TrainingProgram.from_dict(data["training_programs"]["END_6wk"])
    p_hit = TrainingProgram.from_dict(data["training_programs"]["LV_HIT_6wk"])
    s_end = simulate_training_program(p_end, r_adapt=r_adapt, cohort="recreationally_active")
    s_hit = simulate_training_program(p_hit, r_adapt=r_adapt, cohort="recreationally_active")

    obs_map = {
        "end_6wk_vo2peak_fold": float(s_end["fold_changes"]["VO2_max_scale"]),
        "lvhit_6wk_vo2peak_fold": float(s_hit["fold_changes"]["VO2_max_scale"]),
    }
    recs = []
    for pkey, val in obs_map.items():
        spec = data["parameters"][pkey]
        lo, hi = float(spec["confidence_interval"][0]), float(spec["confidence_interval"][1])
        passed = lo <= val <= hi
        assert passed, f"{pkey}={val:.4f} outside [{lo}, {hi}]"
        recs.append({"param_key": pkey, "model_value": val, "ci": [lo, hi], "passed": passed})
    return recs


def test_scribbans_2014_recreational_lvhit_prior():
    run_checks()


def test_scribbans_2014_training_intervention():
    run_intervention_checks()
