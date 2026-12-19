"""Validation tests for Maufroy et al. (2026, Front Physiol, DOI 10.3389/fphys.2026.1840439)."""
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

    res_mict = _simulate_arm(progs["mict"], cohort, overrides)
    res_hiit = _simulate_arm(progs["hiit"], cohort, overrides)

    mict_vo2 = float(res_mict["final_state"]["VO2_max_scale"]) / float(res_mict["initial_state"]["VO2_max_scale"])
    hiit_vo2 = float(res_hiit["final_state"]["VO2_max_scale"]) / float(res_hiit["initial_state"]["VO2_max_scale"])
    mict_sv = float(res_mict["final_state"]["SV_scale"]) / float(res_mict["initial_state"]["SV_scale"])
    hiit_sv = float(res_hiit["final_state"]["SV_scale"]) / float(res_hiit["initial_state"]["SV_scale"])

    observed_map = {
        "mict_vo2max_fold": mict_vo2,
        "hiit_vo2max_fold": hiit_vo2,
        "hiit_minus_mict_vo2max_fold": hiit_vo2 - mict_vo2,
        "mict_qmax_fold": mict_sv,
        "hiit_qmax_fold": hiit_sv,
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
    hiit_vo2 = recs["hiit_vo2max_fold"]
    mict_vo2 = recs["mict_vo2max_fold"]
    mict_q = recs["mict_qmax_fold"]
    hiit_q = recs["hiit_qmax_fold"]
    passed = (hiit_vo2 > mict_vo2) and (mict_q > 1.05) and (hiit_q > 1.05)
    sc = data["structural_constraints"][0]
    return [{
        "paper_id": data["paper_id"],
        "doi": data["doi"],
        "human_verified": bool(data["human_verified"]),
        "constraint_id": sc["id"],
        "rule": sc["rule"],
        "criterion": sc["criterion"],
        "observed": f"HIIT VO2={hiit_vo2:.3f}x vs MICT VO2={mict_vo2:.3f}x; Qmax MICT={mict_q:.3f}x, HIIT={hiit_q:.3f}x",
        "passed": passed,
    }]


def test_maufroy_2026_young_hiit_mict_co():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]" for x in recs if not x["passed"]]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)
