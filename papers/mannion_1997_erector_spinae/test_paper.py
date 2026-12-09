"""Self-contained literature tests for Mannion et al. (1997)."""
from pathlib import Path
from typing import Any, Dict, List
import yaml

from utils.model import load_global_model

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def run_checks(r=None) -> List[Dict[str, Any]]:
    """Validate lumbar paraspinal slow-twitch fraction and anatomical segment ordering."""
    data = load_numbers()
    if r is None:
        r = load_global_model()
    else:
        r.resetAll()

    results: List[Dict[str, Any]] = []
    spec = data["parameters"]["lower_back_alpha_slow"]
    lo, hi = float(spec["confidence_interval"][0]), float(spec["confidence_interval"][1])

    for mp in spec["model_params"]:
        val = float(r[mp])
        passed = lo <= val <= hi
        assert passed, f"[mannion_1997_erector_spinae] {mp}={val:.3f} outside [{lo}, {hi}]"
        results.append({
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "param_key": "lower_back_alpha_slow",
            "model_param": mp,
            "model_value": val,
            "unit": spec["unit"],
            "reported_value": spec["reported_value"],
            "reported_se": spec["reported_se"],
            "ci_min": lo,
            "ci_max": hi,
            "passed": passed,
            "description": spec["description"],
        })

    targets = data["ordering"]["descending_targets"]
    vals = [float(r[t]) for t in targets]
    for i in range(len(vals) - 1):
        assert vals[i] > vals[i + 1], (
            f"[mannion_1997_erector_spinae] Expected {targets[i]} ({vals[i]:.3f}) > {targets[i+1]} ({vals[i+1]:.3f})"
        )
    return results


def run_structural_checks(r=None) -> List[Dict[str, Any]]:
    """Return structured ordering constraint record for Section 3 of REPORT.md."""
    data = load_numbers()
    if r is None:
        r = load_global_model()
    else:
        r.resetAll()
    targets = data["ordering"]["descending_targets"]
    vals = [float(r[t]) for t in targets]
    passed = all(vals[i] > vals[i + 1] for i in range(len(vals) - 1))
    obs = " > ".join(f"{t}={v:.2f}" for t, v in zip(targets, vals))
    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": "postural_to_limb_hierarchy",
            "rule": "Postural lumbar paraspinal muscles have higher Type I slow-twitch fraction than upper-back and limb muscles",
            "criterion": "M_lower_back_alpha_slow > M_upper_back_alpha_slow > M_legs_alpha_slow > M_arms_alpha_slow",
            "observed": obs,
            "passed": passed,
        }
    ]


def test_mannion_1997():
    run_checks()
    run_structural_checks()
