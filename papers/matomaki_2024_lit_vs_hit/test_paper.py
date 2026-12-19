"""Validation tests for Matomaki et al. (2024, PLOS ONE, DOI 10.1371/journal.pone.0307275)."""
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
    cohort = cb.get("category", "untrained")
    overrides = cb.get("overrides") or {}
    progs = data["training_programs"]

    res_lit = _simulate_arm(progs["lit"], cohort, overrides)
    res_hit = _simulate_arm(progs["hit"], cohort, overrides)

    lit_vo2 = float(res_lit["final_state"]["VO2_max_scale"]) / float(res_lit["initial_state"]["VO2_max_scale"])
    hit_vo2 = float(res_hit["final_state"]["VO2_max_scale"]) / float(res_hit["initial_state"]["VO2_max_scale"])
    lit_sv = float(res_lit["final_state"]["SV_scale"]) / float(res_lit["initial_state"]["SV_scale"])
    hit_sv = float(res_hit["final_state"]["SV_scale"]) / float(res_hit["initial_state"]["SV_scale"])

    observed_map = {
        "lit_vo2max_fold": lit_vo2,
        "hit_vo2max_fold": hit_vo2,
        "hit_minus_lit_vo2max_fold": hit_vo2 - lit_vo2,
        "lit_svmax_fold": lit_sv,
        "hit_svmax_fold": hit_sv,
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
    hit_vo2 = recs["hit_vo2max_fold"]
    lit_vo2 = recs["lit_vo2max_fold"]
    passed = hit_vo2 > lit_vo2 + 0.04
    sc = data["structural_constraints"][0]
    return [{
        "paper_id": data["paper_id"],
        "doi": data["doi"],
        "human_verified": bool(data["human_verified"]),
        "constraint_id": sc["id"],
        "rule": sc["rule"],
        "criterion": sc["criterion"],
        "observed": f"HIT VO2={hit_vo2:.3f}x vs LIT VO2={lit_vo2:.3f}x (diff={hit_vo2 - lit_vo2:+.3f})",
        "passed": passed,
    }]


def test_matomaki_2024_lit_vs_hit():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]" for x in recs if not x["passed"]]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)
