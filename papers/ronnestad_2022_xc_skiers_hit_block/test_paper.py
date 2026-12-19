"""Validation tests for Ronnestad et al. (2022, Front Sports Act Living, doi:10.3389/fspor.2022.948127)."""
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
    cohort = cohort_cfg.get("category", "elite")
    overrides = cohort_cfg.get("overrides") or {}
    progs = data["training_programs"]

    res_block = _simulate_arm(progs["block"], cohort, overrides)
    res_con = _simulate_arm(progs["con"], cohort, overrides)

    observed_map = {
        "block_vmax_fold": float(res_block["final_state"]["Maintained_Power_scale"]) / float(res_block["initial_state"]["Maintained_Power_scale"]),
        "con_vmax_fold": float(res_con["final_state"]["Maintained_Power_scale"]) / float(res_con["initial_state"]["Maintained_Power_scale"]),
        "block_v4mmol_fold": float(res_block["final_state"]["Modality_AeroCap"]) / float(res_block["initial_state"]["Modality_AeroCap"]),
        "con_v4mmol_fold": float(res_con["final_state"]["Modality_AeroCap"]) / float(res_con["initial_state"]["Modality_AeroCap"]),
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
    passed = (recs["block_vmax_fold"] > recs["con_vmax_fold"]) and (recs["block_v4mmol_fold"] > recs["con_v4mmol_fold"])
    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": data["structural_constraints"][0]["id"],
            "rule": data["structural_constraints"][0]["rule"],
            "criterion": data["structural_constraints"][0]["criterion"],
            "observed": (
                f"BLOCK Vmax={recs['block_vmax_fold']:.4f}x vs CON={recs['con_vmax_fold']:.4f}x; "
                f"BLOCK V@4mmol={recs['block_v4mmol_fold']:.4f}x vs CON={recs['con_v4mmol_fold']:.4f}x"
            ),
            "passed": passed,
        }
    ]


def test_ronnestad_2022_xc_skiers_hit_block():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]" for x in recs if not x["passed"]]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)
