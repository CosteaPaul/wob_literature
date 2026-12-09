"""Validation tests for Granata et al. (2016, FASEB J, PMID 26572168) SIT vs HIIT vs STCT."""
from pathlib import Path
from typing import Any, Dict, List
import yaml

from utils.training import TrainingProgram, simulate_training_program

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def _run_arms(data: Dict[str, Any]) -> Dict[str, Any]:
    cohort_cfg = data.get("cohort_baseline", {})
    out = {}
    for key, pdict in data["training_programs"].items():
        prog = TrainingProgram.from_dict(pdict)
        out[key] = simulate_training_program(
            prog,
            cohort=cohort_cfg.get("category", "recreationally_active"),
            initial_state=cohort_cfg.get("overrides") or None,
        )
    return out


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    arms = _run_arms(data)
    sit = arms["SIT_4wk"]
    init = sit["initial_state"]
    fin = sit["final_state"]

    observed_map = {
        "sit_4wk_mito_respiration_fold": float(fin["legs_AeroCap"]) / float(init["legs_AeroCap"]),
        "sit_4wk_cs_content_fold": float(fin["legs_Vv_mito"]) / float(init["legs_Vv_mito"]),
        "sit_4wk_intrinsic_quality_fold": float(fin["legs_Q_mito"]),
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
    arms = _run_arms(data)
    sit = arms["SIT_4wk"]
    stct = arms["STCT_4wk"]
    sit_cap = float(sit["final_state"]["legs_AeroCap"]) / float(sit["initial_state"]["legs_AeroCap"])
    stct_cap = float(stct["final_state"]["legs_AeroCap"]) / float(stct["initial_state"]["legs_AeroCap"])
    sit_q = float(sit["final_state"]["legs_Q_mito"])
    passed = (sit_cap > stct_cap) and (sit_q > 1.10)
    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": data["structural_constraints"][0]["id"],
            "rule": data["structural_constraints"][0]["rule"],
            "criterion": data["structural_constraints"][0]["criterion"],
            "observed": f"SIT_AeroCap={sit_cap:.3f}x, STCT_AeroCap={stct_cap:.3f}x, SIT_Q_mito={sit_q:.3f}",
            "passed": passed,
        }
    ]


def test_granata_2016_sit_vs_hiit_mict():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]" for x in recs if not x["passed"]]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)
