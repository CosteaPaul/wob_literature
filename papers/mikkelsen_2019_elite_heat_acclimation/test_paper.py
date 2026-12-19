"""Validation tests for Mikkelsen et al. (2019, Front Physiol 10:1372) & Oberholzer et al. (2019, 10:1379)."""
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

    res_heat = _simulate_arm(progs["heat"], cohort, overrides)
    res_con = _simulate_arm(progs["con"], cohort, overrides)

    observed_map = {
        "heat_vo2max_fold": float(res_heat["final_state"]["VO2_max_scale"]) / float(res_heat["initial_state"]["VO2_max_scale"]),
        "con_vo2max_fold": float(res_con["final_state"]["VO2_max_scale"]) / float(res_con["initial_state"]["VO2_max_scale"]),
        "heat_tt_power_fold": float(res_heat["final_state"]["Maintained_Power_scale"]) / float(res_heat["initial_state"]["Maintained_Power_scale"]),
        "con_tt_power_fold": float(res_con["final_state"]["Maintained_Power_scale"]) / float(res_con["initial_state"]["Maintained_Power_scale"]),
        "heat_ippo_fold": float(res_heat["final_state"]["Total_MaxPower"]) / float(res_heat["initial_state"]["Total_MaxPower"]),
        "con_ippo_fold": float(res_con["final_state"]["Total_MaxPower"]) / float(res_con["initial_state"]["Total_MaxPower"]),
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
    tt_diff = abs(recs["heat_tt_power_fold"] - recs["con_tt_power_fold"])
    vo2_diff = abs(recs["heat_vo2max_fold"] - recs["con_vo2max_fold"])
    passed = (tt_diff < 0.03) and (vo2_diff < 0.04)
    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": data["structural_constraints"][0]["id"],
            "rule": data["structural_constraints"][0]["rule"],
            "criterion": data["structural_constraints"][0]["criterion"],
            "observed": f"|dTT|={tt_diff:.4f}, |dVO2|={vo2_diff:.4f}",
            "passed": passed,
        }
    ]


def test_mikkelsen_2019_elite_heat_acclimation():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]" for x in recs if not x["passed"]]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)
