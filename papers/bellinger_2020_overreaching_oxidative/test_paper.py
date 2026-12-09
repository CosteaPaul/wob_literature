"""Validation tests for Bellinger et al. (2020, MSSE, PMID 31318715) AF vs FOR in elite runners."""
from pathlib import Path
from typing import Any, Dict, List
import yaml

from utils.training import TrainingProgram, simulate_training_program

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def _run_groups(data: Dict[str, Any]):
    cohort_cfg = data.get("cohort_baseline", {})
    out = {}
    for k, pdict in data["training_programs"].items():
        prog = TrainingProgram.from_dict(pdict)
        out[k] = simulate_training_program(
            prog,
            cohort=cohort_cfg.get("category", "elite"),
            initial_state=cohort_cfg.get("overrides") or None,
        )
    return out


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    res = _run_groups(data)
    af_snaps = res["AF_sustainable_overload"]["phase_snapshots"]
    for_snaps = res["FOR_overreached_overload"]["phase_snapshots"]

    # Index 0 = end of NormTr (pre-HVTr), index 3 = end of HVTr Wk3
    af_fold = float(af_snaps[3]["legs_AeroCap"]) / float(af_snaps[0]["legs_AeroCap"])
    for_fold = float(for_snaps[3]["legs_AeroCap"]) / float(for_snaps[0]["legs_AeroCap"])

    observed_map = {
        "af_hvtr_oxidative_capacity_fold": af_fold,
        "for_hvtr_oxidative_capacity_fold": for_fold,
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
    res = _run_groups(data)
    af_snaps = res["AF_sustainable_overload"]["phase_snapshots"]
    for_snaps = res["FOR_overreached_overload"]["phase_snapshots"]
    af_fold = float(af_snaps[3]["legs_AeroCap"]) / float(af_snaps[0]["legs_AeroCap"])
    for_fold = float(for_snaps[3]["legs_AeroCap"]) / float(for_snaps[0]["legs_AeroCap"])
    passed = for_fold < af_fold
    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": data["structural_constraints"][0]["id"],
            "rule": data["structural_constraints"][0]["rule"],
            "criterion": data["structural_constraints"][0]["criterion"],
            "observed": f"AF_HVTr={af_fold:.3f}x vs FOR_HVTr={for_fold:.3f}x",
            "passed": passed,
        }
    ]


def test_bellinger_2020():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]" for x in recs if not x["passed"]]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)
