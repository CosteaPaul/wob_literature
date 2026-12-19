"""Validation tests for Vikmoen et al. (2016, PLOS ONE, DOI 10.1371/journal.pone.0150799)."""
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

    res_es = _simulate_arm(progs["e_plus_s"], cohort, overrides)
    res_e = _simulate_arm(progs["e_only"], cohort, overrides)

    es_vo2 = float(res_es["final_state"]["VO2_max_scale"]) / float(res_es["initial_state"]["VO2_max_scale"])
    e_vo2 = float(res_e["final_state"]["VO2_max_scale"]) / float(res_e["initial_state"]["VO2_max_scale"])
    es_csa = float(res_es["final_state"]["M_legs_A_CSA_total"]) / float(res_es["initial_state"]["M_legs_A_CSA_total"])

    observed_map = {
        "es_vo2max_fold": es_vo2,
        "e_vo2max_fold": e_vo2,
        "es_fiber_csa_fold": es_csa,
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
    csa_fold = recs["es_fiber_csa_fold"]
    vo2_diff = abs(recs["es_vo2max_fold"] - recs["e_vo2max_fold"])
    passed = (csa_fold > 1.05) and (vo2_diff < 0.04)
    sc = data["structural_constraints"][0]
    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": sc["id"],
            "rule": sc["rule"],
            "criterion": sc["criterion"],
            "observed": f"es_fiber_csa_fold={csa_fold:.4f}, |dVO2|={vo2_diff:.4f}",
            "passed": passed,
        }
    ]


def test_vikmoen_2016_women_strength_run():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]" for x in recs if not x["passed"]]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)
