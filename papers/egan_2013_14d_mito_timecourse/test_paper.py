"""Validation tests for Egan et al. (2013, PLOS ONE, DOI 10.1371/journal.pone.0074098)."""
from pathlib import Path
from typing import Any, Dict, List
import yaml

from wob_physio.training import TrainingProgram, simulate_training_program

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    cb = data.get("cohort_baseline", {})
    cohort = cb.get("category", "sedentary")
    overrides = cb.get("overrides") or {}
    prog = TrainingProgram.from_dict(data["training_programs"]["endurance_14d"])
    res = simulate_training_program(prog, cohort=cohort, initial_state=overrides or None)

    vo2_fold = float(res["final_state"]["VO2_max_scale"]) / float(res["initial_state"]["VO2_max_scale"])
    cs_fold = float(res["final_state"]["legs_Vv_mito"]) / float(res["initial_state"]["legs_Vv_mito"])

    observed_map = {
        "vo2peak_14d_fold": vo2_fold,
        "cs_protein_14d_fold": cs_fold,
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
    vo2_f = recs["vo2peak_14d_fold"]
    cs_f = recs["cs_protein_14d_fold"]
    passed = (vo2_f > 1.08) and (cs_f > 1.15)
    sc = data["structural_constraints"][0]
    return [{
        "paper_id": data["paper_id"],
        "doi": data["doi"],
        "human_verified": bool(data["human_verified"]),
        "constraint_id": sc["id"],
        "rule": sc["rule"],
        "criterion": sc["criterion"],
        "observed": f"14d daily cycling: VO2peak={vo2_f:.3f}x, Vv_mito={cs_f:.3f}x",
        "passed": passed,
    }]


def test_egan_2013_14d_mito_timecourse():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]" for x in recs if not x["passed"]]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)
