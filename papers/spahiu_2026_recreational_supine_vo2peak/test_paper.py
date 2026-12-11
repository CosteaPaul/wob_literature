"""Population VO2max_rel prior validation for spahiu_2026_recreational_supine_vo2peak."""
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
    records: List[Dict[str, Any]] = []
    for pkey, spec in data["parameters"].items():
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
            "reported_se": spec.get("reported_se"),
            "ci_min": lo,
            "ci_max": hi,
            "passed": passed,
            "description": spec["description"],
        })
    return records


def test_spahiu_2026_recreational_supine_vo2peak_prior():
    run_checks()
