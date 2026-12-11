"""Population VO2max_rel prior validation for iversen_2025_taekwondo_national."""
from pathlib import Path
from typing import Any, Dict, List
import yaml

from wob_physio import resolve_prior

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    obs_by_sex = {obs["stratum"]["sex"]: obs for obs in data["observations"]}
    param_sex = {
        "vo2max_rel_stratum_prior": "F",
        "vo2max_rel_male_stratum_prior": "M",
    }
    records: List[Dict[str, Any]] = []
    for pkey, spec in data["parameters"].items():
        sex = param_sex[pkey]
        obs = obs_by_sex[sex]
        st = obs["stratum"]
        prior = resolve_prior(
            obs["param"],
            sex=st.get("sex", "all"),
            age_group=st.get("age_group"),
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
            "reported_se": spec.get("reported_se"),
            "ci_min": lo,
            "ci_max": hi,
            "passed": passed,
            "description": spec["description"],
        })
    return records


def test_iversen_2025_taekwondo_national_prior():
    run_checks()
