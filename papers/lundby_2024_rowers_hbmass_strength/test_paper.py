"""Validation tests for Lundby et al. (2024, J Appl Physiol, DOI 10.1152/japplphysiol.00587.2023)."""
from pathlib import Path
from typing import Any, Dict, List
import yaml

from wob_physio.training import TrainingProgram, simulate_training_program

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def _simulate_arm(arm_cfg: Dict[str, Any], cohort: str, overrides: Dict[str, Any]):
    prog = TrainingProgram.from_dict(arm_cfg)
    return simulate_training_program(prog, cohort=cohort, initial_state=overrides)


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    cb = data.get("cohort_baseline", {})
    cohort = cb.get("category", "elite")
    overrides = cb.get("overrides") or {}
    progs = data["training_programs"]

    res_10 = _simulate_arm(progs["ten_set"], cohort, overrides)
    res_3 = _simulate_arm(progs["three_set"], cohort, overrides)

    v10 = float(res_10["final_state"]["VO2_max_scale"]) / float(res_10["initial_state"]["VO2_max_scale"])
    v3 = float(res_3["final_state"]["VO2_max_scale"]) / float(res_3["initial_state"]["VO2_max_scale"])
    v_pool = 0.5 * (v10 + v3)

    observed_map = {
        "ten_set_vo2peak_fold": v10,
        "three_set_vo2peak_fold": v3,
        "pooled_vo2peak_fold": v_pool,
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
    recs = {x["param_key"]: x["model_value"] for x in run_checks(r=r)}
    diff = abs(recs["ten_set_vo2peak_fold"] - recs["three_set_vo2peak_fold"])
    passed = diff < 0.03
    sc = data["structural_constraints"][0]
    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": sc["id"],
            "rule": sc["rule"],
            "criterion": sc["criterion"],
            "observed": f"|10-SET - 3-SET|={diff:.4f}",
            "passed": passed,
        }
    ]


def test_lundby_2024_rowers_hbmass_strength():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]" for x in recs if not x["passed"]]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)
