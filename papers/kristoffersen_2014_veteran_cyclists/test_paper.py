"""Validation tests for Kristoffersen et al. (2014, Front Physiol, doi:10.3389/fphys.2014.00034)."""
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

    res_fccg = _simulate_arm(progs["fccg"], cohort, overrides)
    res_lctg = _simulate_arm(progs["lctg"], cohort, overrides)

    observed_map = {
        "fccg_vo2max_fold": float(res_fccg["final_state"]["VO2_max_scale"]) / float(res_fccg["initial_state"]["VO2_max_scale"]),
        "lctg_vo2max_fold": float(res_lctg["final_state"]["VO2_max_scale"]) / float(res_lctg["initial_state"]["VO2_max_scale"]),
        "fccg_tt30_power_fold": float(res_fccg["final_state"]["Maintained_Power_scale"]) / float(res_fccg["initial_state"]["Maintained_Power_scale"]),
        "lctg_tt30_power_fold": float(res_lctg["final_state"]["Maintained_Power_scale"]) / float(res_lctg["initial_state"]["Maintained_Power_scale"]),
        "fccg_lt_power_fold": float(res_fccg["final_state"]["Modality_AeroCap"]) / float(res_fccg["initial_state"]["Modality_AeroCap"]),
        "lctg_lt_power_fold": float(res_lctg["final_state"]["Modality_AeroCap"]) / float(res_lctg["initial_state"]["Modality_AeroCap"]),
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
    passed = (recs["fccg_vo2max_fold"] > 1.01) and (recs["fccg_tt30_power_fold"] > 1.01)
    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": data["structural_constraints"][0]["id"],
            "rule": data["structural_constraints"][0]["rule"],
            "criterion": data["structural_constraints"][0]["criterion"],
            "observed": f"FCCG VO2={recs['fccg_vo2max_fold']:.4f}x, TT30={recs['fccg_tt30_power_fold']:.4f}x",
            "passed": passed,
        }
    ]


def test_kristoffersen_2014_veteran_cyclists():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]" for x in recs if not x["passed"]]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)
