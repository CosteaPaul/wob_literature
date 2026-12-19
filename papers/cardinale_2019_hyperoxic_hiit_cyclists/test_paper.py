"""Validation tests for Cardinale et al. (2019, Front Physiol, doi:10.3389/fphys.2019.00730)."""
from pathlib import Path
from typing import Any, Dict, List
import yaml

from wob_physio.training import TrainingProgram, simulate_training_program

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def _simulate_arm(arm_cfg: Dict[str, Any], cohort: str, overrides: Dict[str, float]):
    prog = TrainingProgram.from_dict(arm_cfg)
    return simulate_training_program(prog, cohort=cohort, initial_state=overrides or None)


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    cohort_cfg = data.get("cohort_baseline", {})
    cohort = cohort_cfg.get("category", "trained")
    overrides = cohort_cfg.get("overrides") or {}
    progs = data["training_programs"]

    res_norm = _simulate_arm(progs["norm"], cohort, overrides)
    res_hyper = _simulate_arm(progs["hyper"], cohort, overrides)

    observed_map = {
        "norm_vo2max_fold": float(res_norm["final_state"]["VO2_max_scale"]) / float(res_norm["initial_state"]["VO2_max_scale"]),
        "hyper_vo2max_fold": float(res_hyper["final_state"]["VO2_max_scale"]) / float(res_hyper["initial_state"]["VO2_max_scale"]),
        "norm_tt20_power_fold": float(res_norm["final_state"]["Maintained_Power_scale"]) / float(res_norm["initial_state"]["Maintained_Power_scale"]),
        "hyper_tt20_power_fold": float(res_hyper["final_state"]["Maintained_Power_scale"]) / float(res_hyper["initial_state"]["Maintained_Power_scale"]),
        "norm_cs_activity_fold": float(res_norm["final_state"]["legs_Vv_mito"]) / float(res_norm["initial_state"]["legs_Vv_mito"]),
        "hyper_cs_activity_fold": float(res_hyper["final_state"]["legs_Vv_mito"]) / float(res_hyper["initial_state"]["legs_Vv_mito"]),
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
    norm_dvo2 = abs(recs["norm_vo2max_fold"] - 1.0)
    hyper_dvo2 = abs(recs["hyper_vo2max_fold"] - 1.0)
    passed = (norm_dvo2 < 0.03) and (hyper_dvo2 < 0.03)
    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": data["structural_constraints"][0]["id"],
            "rule": data["structural_constraints"][0]["rule"],
            "criterion": data["structural_constraints"][0]["criterion"],
            "observed": f"|NORM_dVO2|={norm_dvo2:.4f}, |HYPER_dVO2|={hyper_dvo2:.4f}",
            "passed": passed,
        }
    ]


def test_cardinale_2019_hyperoxic_hiit_cyclists():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]" for x in recs if not x["passed"]]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)
