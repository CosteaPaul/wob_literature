"""Validation tests for Saner et al. (2021, Mol Metab, PMC7704425) sleep restriction & mitochondria.

Tests whether the adaptation model captures the -18% reduction in intrinsic mitochondrial
respiratory function after 5 nights of 4 h sleep restriction (88.4 -> 72.5 pmol O2/s/mg)
and its preservation when 3 HIIE sessions are performed (81.2 -> 80.5 pmol O2/s/mg).
"""
from pathlib import Path
from typing import Any, Dict, List
import yaml

from wob_physio.training import TrainingProgram, simulate_training_program

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def _simulate_group(group_cfg: Dict[str, Any], cohort: str):
    prog = TrainingProgram.from_dict(group_cfg)
    return simulate_training_program(prog, cohort=cohort)


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    cohort = data.get("cohort_baseline", {}).get("category", "recreationally_active")
    progs = data["training_programs"]

    res_sr = _simulate_group(progs["SR_4h"], cohort)
    res_srex = _simulate_group(progs["SR_EX_4h_HIIE"], cohort)

    sr_q_fold = float(res_sr["final_state"]["legs_Q_mito"]) / max(1e-6, float(res_sr["initial_state"]["legs_Q_mito"]))
    srex_q_fold = float(res_srex["final_state"]["legs_Q_mito"]) / max(1e-6, float(res_srex["initial_state"]["legs_Q_mito"]))

    observed_map = {
        "sr_5d_mito_respiration_fold": sr_q_fold,
        "sr_ex_5d_mito_respiration_fold": srex_q_fold,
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
            "reported_se": spec["reported_se"],
            "ci_min": lo,
            "ci_max": hi,
            "passed": lo <= obs_val <= hi,
            "description": spec["description"],
        })
    return records


def run_structural_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    recs = {x["param_key"]: x["model_value"] for x in run_checks(r=r)}
    sr_f = recs["sr_5d_mito_respiration_fold"]
    srex_f = recs["sr_ex_5d_mito_respiration_fold"]
    passed = (sr_f < 0.92) and (srex_f > sr_f + 0.08)
    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": data["structural_constraints"][0]["id"],
            "rule": data["structural_constraints"][0]["rule"],
            "criterion": data["structural_constraints"][0]["criterion"],
            "observed": f"legs_Q_mito fold: SR={sr_f:.3f}, SR+EX={srex_f:.3f}",
            "passed": passed,
        }
    ]


def test_saner_2021():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]" for x in recs if not x["passed"]]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)


def test_sleep_opportunity_reaches_model():
    progs = load_numbers()["training_programs"]
    assert _simulate_group(progs["NS_8h"], "recreationally_active")["final_state"]["sleep_opportunity_h"] == 8.0
    assert _simulate_group(progs["SR_4h"], "recreationally_active")["final_state"]["sleep_opportunity_h"] == 4.0
