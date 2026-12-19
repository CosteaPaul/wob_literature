"""Validation tests for Treff et al. (2017, Front Physiol, doi:10.3389/fphys.2017.00515)."""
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

    res_pyr = _simulate_arm(progs["pyr"], cohort, overrides)
    res_pol = _simulate_arm(progs["pol"], cohort, overrides)

    observed_map = {
        "pyr_vo2max_fold": float(res_pyr["final_state"]["VO2_max_scale"]) / float(res_pyr["initial_state"]["VO2_max_scale"]),
        "pol_vo2max_fold": float(res_pol["final_state"]["VO2_max_scale"]) / float(res_pol["initial_state"]["VO2_max_scale"]),
        "pyr_p2000_fold": float(res_pyr["final_state"]["Maintained_Power_scale"]) / float(res_pyr["initial_state"]["Maintained_Power_scale"]),
        "pol_p2000_fold": float(res_pol["final_state"]["Maintained_Power_scale"]) / float(res_pol["initial_state"]["Maintained_Power_scale"]),
        "pyr_p4bla_fold": float(res_pyr["final_state"]["Modality_AeroCap"]) / float(res_pyr["initial_state"]["Modality_AeroCap"]),
        "pol_p4bla_fold": float(res_pol["final_state"]["Modality_AeroCap"]) / float(res_pol["initial_state"]["Modality_AeroCap"]),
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
    vo2_diff = abs(recs["pol_vo2max_fold"] - recs["pyr_vo2max_fold"])
    p2000_diff = abs(recs["pol_p2000_fold"] - recs["pyr_p2000_fold"])
    passed = (vo2_diff < 0.04) and (p2000_diff < 0.04)
    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": data["structural_constraints"][0]["id"],
            "rule": data["structural_constraints"][0]["rule"],
            "criterion": data["structural_constraints"][0]["criterion"],
            "observed": f"|dVO2|={vo2_diff:.4f}, |dP2000|={p2000_diff:.4f}",
            "passed": passed,
        }
    ]


def test_treff_2017_elite_rowers_pol_pyr():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]" for x in recs if not x["passed"]]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)
