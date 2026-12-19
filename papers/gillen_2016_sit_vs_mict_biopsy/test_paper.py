"""Validation tests for Gillen et al. (2016, PLOS ONE, DOI 10.1371/journal.pone.0154075)."""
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
    return simulate_training_program(prog, cohort=cohort, initial_state=overrides or None)


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    cb = data.get("cohort_baseline", {})
    cohort = cb.get("category", "sedentary")
    overrides = cb.get("overrides") or {}
    progs = data["training_programs"]

    res_sit = _simulate_arm(progs["sit"], cohort, overrides)
    res_mict = _simulate_arm(progs["mict"], cohort, overrides)

    sit_vo2 = float(res_sit["final_state"]["VO2_max_scale"]) / float(res_sit["initial_state"]["VO2_max_scale"])
    mict_vo2 = float(res_mict["final_state"]["VO2_max_scale"]) / float(res_mict["initial_state"]["VO2_max_scale"])
    sit_cs = float(res_sit["final_state"]["legs_Vv_mito"]) / float(res_sit["initial_state"]["legs_Vv_mito"])
    mict_cs = float(res_mict["final_state"]["legs_Vv_mito"]) / float(res_mict["initial_state"]["legs_Vv_mito"])

    observed_map = {
        "sit_vo2peak_fold": sit_vo2,
        "mict_vo2peak_fold": mict_vo2,
        "sit_cs_fold": sit_cs,
        "mict_cs_fold": mict_cs,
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
    sit_vo2 = recs["sit_vo2peak_fold"]
    mict_vo2 = recs["mict_vo2peak_fold"]
    sit_cs = recs["sit_cs_fold"]
    mict_cs = recs["mict_cs_fold"]
    passed = (sit_vo2 > 1.10) and (mict_vo2 > 1.10) and (sit_cs > 1.15) and (mict_cs > 1.15)
    sc = data["structural_constraints"][0]
    return [{
        "paper_id": data["paper_id"],
        "doi": data["doi"],
        "human_verified": bool(data["human_verified"]),
        "constraint_id": sc["id"],
        "rule": sc["rule"],
        "criterion": sc["criterion"],
        "observed": f"SIT VO2={sit_vo2:.3f}x CS={sit_cs:.3f}x; MICT VO2={mict_vo2:.3f}x CS={mict_cs:.3f}x",
        "passed": passed,
    }]


def test_gillen_2016_sit_vs_mict_biopsy():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]" for x in recs if not x["passed"]]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)
