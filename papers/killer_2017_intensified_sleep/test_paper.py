"""Validation tests for Killer et al. (2017, J Sports Sci, PMID 26406911) intensified cycling & sleep.

Tests whether the adaptation model captures the decline in sleep efficiency
(83.1% -> 77.8%, -5.3 pp) and percentage sleep time (87.9% -> 82.5%, -5.4 pp)
during 9 days of intensified training in highly-trained cyclists.
"""
from pathlib import Path
from typing import Any, Dict, List
import yaml

from wob_physio.training import TrainingProgram, simulate_training_program

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def _simulate_killer(data: Dict[str, Any]):
    cohort_cfg = data.get("cohort_baseline", {})
    prog = TrainingProgram.from_dict(data["training_program"])
    return simulate_training_program(
        prog,
        cohort=cohort_cfg.get("category", "elite"),
        initial_state=cohort_cfg.get("overrides") or None,
    )


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    res = _simulate_killer(data)
    snap_base, snap_it = res["phase_snapshots"]

    if "Sleep_eff" in snap_it and "Sleep_eff" in snap_base:
        se_delta_pp = 100.0 * (float(snap_it["Sleep_eff"]) - float(snap_base["Sleep_eff"]))
    else:
        se_delta_pp = 0.0

    if "Sleep_duration_h" in snap_it and "Sleep_duration_h" in snap_base:
        tib_base = max(1e-6, float(snap_base.get("sleep_opportunity_h", 8.0)))
        tib_it = max(1e-6, float(snap_it.get("sleep_opportunity_h", 8.0)))
        pct_sleep_delta_pp = 100.0 * (
            float(snap_it["Sleep_duration_h"]) / tib_it
            - float(snap_base["Sleep_duration_h"]) / tib_base
        )
    else:
        pct_sleep_delta_pp = se_delta_pp

    observed_map = {
        "it_9d_sleep_efficiency_drop_pp": se_delta_pp,
        "it_9d_pct_sleep_time_drop_pp": pct_sleep_delta_pp,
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
    res = _simulate_killer(data)
    snap_base, snap_it = res["phase_snapshots"]

    if "Sleep_eff" in snap_it and "Sleep_eff" in snap_base:
        se_delta_pp = 100.0 * (float(snap_it["Sleep_eff"]) - float(snap_base["Sleep_eff"]))
        passed = se_delta_pp < -1.5
        obs = f"Sleep_eff delta = {se_delta_pp:.2f} pp"
    else:
        passed = False
        obs = f"Sleep_eff not yet modeled in adaptation.ant (IT9d OT={float(snap_it['Overtraining_load']):.3f})"

    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": data["structural_constraints"][0]["id"],
            "rule": data["structural_constraints"][0]["rule"],
            "criterion": data["structural_constraints"][0]["criterion"],
            "observed": obs,
            "passed": passed,
        }
    ]


def test_killer_2017():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]" for x in recs if not x["passed"]]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)
