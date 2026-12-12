"""Adaptation validation checks for bellenger_2021_overreaching_runners."""
from pathlib import Path
from typing import Any, Dict, List
import yaml

from wob_physio import TrainingProgram, simulate_training_program

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    prog = TrainingProgram.from_dict(data["training_program"])
    fz = float(data["cohort_baseline"]["fitness_z"])
    sim = simulate_training_program(prog, fitness_z=fz)
    folds = sim["fold_changes"]

    records: List[Dict[str, Any]] = []
    for pkey, spec in data["parameters"].items():
        state_key = spec["model_params"][0].split(":", 1)[-1].strip()
        val = float(folds[state_key])
        lo, hi = float(spec["confidence_interval"][0]), float(spec["confidence_interval"][1])
        passed = lo <= val <= hi
        records.append({
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "param_key": pkey,
            "model_param": spec["model_params"][0],
            "model_value": val,
            "unit": spec["unit"],
            "reported_value": spec["reported_value"],
            "reported_se": spec.get("reported_se"),
            "ci_min": lo,
            "ci_max": hi,
            "passed": passed,
            "description": spec["description"],
        })
    return records


def test_bellenger_2021_overreaching_runners():
    recs = run_checks()
    failed = [f"{r['param_key']}: {r['model_value']:.4f} not in [{r['ci_min']:.3f}, {r['ci_max']:.3f}]" for r in recs if not r["passed"]]
    assert not failed, "; ".join(failed)
