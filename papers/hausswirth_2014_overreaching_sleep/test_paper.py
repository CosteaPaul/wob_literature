"""Validation tests for Hausswirth et al. (2014, MSSE, PMID 24091995) overreaching & sleep.

Tests whether the adaptation model captures the reversible decline in sleep efficiency
(-1.6% +/- 0.7%) and sleep duration (-7.9% +/- 6.7%) during 3-wk functional overreaching
and recovery during a 2-wk taper.
"""
from pathlib import Path
from typing import Any, Dict, List
import yaml

from wob_physio.training import TrainingProgram, simulate_training_program

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def _simulate_hausswirth(data: Dict[str, Any]):
    cohort_cfg = data.get("cohort_baseline", {})
    prog = TrainingProgram.from_dict(data["training_program"])
    return simulate_training_program(
        prog,
        cohort=cohort_cfg.get("category", "trained"),
        initial_state=cohort_cfg.get("overrides") or None,
    )


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    res = _simulate_hausswirth(data)
    snap_base, snap_ov, _snap_taper = res["phase_snapshots"]

    if "Sleep_eff" in snap_ov and "Sleep_eff" in snap_base:
        se_rel = (float(snap_ov["Sleep_eff"]) - float(snap_base["Sleep_eff"])) / max(1e-6, float(snap_base["Sleep_eff"]))
    else:
        se_rel = 0.0

    if "Sleep_duration_rel" in snap_ov and "Sleep_duration_rel" in snap_base:
        sd_rel = (float(snap_ov["Sleep_duration_rel"]) - float(snap_base["Sleep_duration_rel"])) / max(1e-6, float(snap_base["Sleep_duration_rel"]))
    else:
        sd_rel = 0.0

    observed_map = {
        "for_overload_sleep_efficiency_rel_change": se_rel,
        "for_overload_sleep_duration_rel_change": sd_rel,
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
    res = _simulate_hausswirth(data)
    snap_base, snap_ov, snap_taper = res["phase_snapshots"]

    has_sleep = all("Sleep_eff" in s for s in (snap_base, snap_ov, snap_taper))
    if has_sleep:
        se_b = float(snap_base["Sleep_eff"])
        se_o = float(snap_ov["Sleep_eff"])
        se_t = float(snap_taper["Sleep_eff"])
        passed = (se_o < se_b) and (se_t > se_o)
        obs = f"Sleep_eff: Base={se_b:.4f} -> Overload={se_o:.4f} -> Taper={se_t:.4f}"
    else:
        passed = False
        obs = f"Sleep_eff not yet modeled in adaptation.ant (Overload OT={float(snap_ov['Overtraining_load']):.3f})"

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


def test_hausswirth_2014():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]" for x in recs if not x["passed"]]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)
