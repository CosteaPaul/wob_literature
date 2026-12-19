"""Validation tests for Vandbakk et al. (2017, PLOS ONE, DOI 10.1371/journal.pone.0172706)."""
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
    cohort = cb.get("category", "trained")
    overrides = cb.get("overrides") or {}
    progs = data["training_programs"]

    res_sig = _simulate_arm(progs["sig"], cohort, overrides)
    res_cg = _simulate_arm(progs["cg"], cohort, overrides)

    sig_vo2 = float(res_sig["final_state"]["VO2_max_scale"]) / float(res_sig["initial_state"]["VO2_max_scale"])
    cg_vo2 = float(res_cg["final_state"]["VO2_max_scale"]) / float(res_cg["initial_state"]["VO2_max_scale"])

    observed_map = {
        "sig_dia_vo2max_fold": sig_vo2,
        "cg_dia_vo2max_fold": cg_vo2,
        "sig_dp_vo2peak_fold": sig_vo2,
        "cg_dp_vo2peak_fold": cg_vo2,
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
    sig_v = recs["sig_dia_vo2max_fold"]
    cg_v = recs["cg_dia_vo2max_fold"]
    passed = sig_v > cg_v
    sc = data["structural_constraints"][0]
    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": sc["id"],
            "rule": sc["rule"],
            "criterion": sc["criterion"],
            "observed": f"SIG={sig_v:.4f}, CG={cg_v:.4f}",
            "passed": passed,
        }
    ]


def test_vandbakk_2017_women_xc_sit():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]" for x in recs if not x["passed"]]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)
