"""Population VO2max_rel prior validation for jozkow_2019_middleaged_marathoners."""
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
    obs_by_param = {obs["param"]: obs for obs in data["observations"]}
    param_map = {
        "vo2max_rel_stratum_prior": "VO2max_rel",
        "hr_max_stratum_prior": "HR_max",
    }
    records: List[Dict[str, Any]] = []
    for pkey, spec in data["parameters"].items():
        obs = obs_by_param[param_map[pkey]]
        st = obs["stratum"]
        prior = resolve_prior(
            obs["param"],
            sex=st.get("sex", "all"),
            age_yr=st.get("age_yr"),
            age_range=st.get("age_range"),
            fitness_z=st.get("fitness_z"),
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


def test_jozkow_2019_middleaged_marathoners_prior():
    run_checks()
