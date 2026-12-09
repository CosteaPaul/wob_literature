"""Validation tests for Flockhart et al. (2021, Cell Metabolism) progressive HIIT overload.

Tests whether the adaptation model captures the Week 3 excessive HIIT (152 min/wk)
intrinsic mitochondrial functional impairment (-40%) and Week 4 recovery rebound
(53 min/wk taper) observed in 11/11 recreationally active subjects (NCT04753021).
"""
from pathlib import Path
from typing import Any, Dict, List
import yaml

from utils.training import TrainingProgram, simulate_training_program

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def _simulate_flockhart(data: Dict[str, Any]):
    cohort_cfg = data.get("cohort_baseline", {})
    prog = TrainingProgram.from_dict(data["training_program"])
    return simulate_training_program(
        prog,
        cohort=cohort_cfg.get("category", "recreationally_active"),
        initial_state=cohort_cfg.get("overrides") or None,
    )


def run_checks(r=None) -> List[Dict[str, Any]]:
    """Evaluate Flockhart et al. (2021) LT -> MT -> ET/MAL -> RE trajectory."""
    data = load_numbers()
    res = _simulate_flockhart(data)
    init_cap = float(res["initial_state"]["legs_AeroCap"])
    snap_lt, snap_mt, snap_et, snap_re = res["phase_snapshots"]

    et_fold = float(snap_et["legs_AeroCap"]) / init_cap
    re_over_et = float(snap_re["legs_AeroCap"]) / float(snap_et["legs_AeroCap"])
    et_ot = float(snap_et["Overtraining_load"])

    observed_map = {
        "et_wk3_intrinsic_mito_respiration_fold": et_fold,
        "re_wk4_intrinsic_mito_recovery_ratio": re_over_et,
        "et_wk3_overtraining_load_triggered": et_ot,
    }

    records: List[Dict[str, Any]] = []
    for pkey, obs_val in observed_map.items():
        spec = data["parameters"][pkey]
        lo, hi = float(spec["confidence_interval"][0]), float(spec["confidence_interval"][1])
        passed = lo <= obs_val <= hi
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
            "passed": passed,
            "description": spec["description"],
        })

    return records


def run_structural_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    res = _simulate_flockhart(data)
    init_cap = float(res["initial_state"]["legs_AeroCap"])
    snap_lt, snap_mt, snap_et, snap_re = res["phase_snapshots"]

    lt_f = float(snap_lt["legs_AeroCap"]) / init_cap
    mt_f = float(snap_mt["legs_AeroCap"]) / init_cap
    et_f = float(snap_et["legs_AeroCap"]) / init_cap
    re_f = float(snap_re["legs_AeroCap"]) / init_cap
    et_ot = float(snap_et["Overtraining_load"])
    et_scope = float(snap_et["Additive_Scope"])
    et_ceil = float(snap_et["SusMS_ceiling"])

    passed = (et_ot > 0.20) and (et_f < mt_f) and (re_f > et_f)
    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": data["structural_constraints"][0]["id"],
            "rule": data["structural_constraints"][0]["rule"],
            "criterion": data["structural_constraints"][0]["criterion"],
            "observed": (
                f"AeroCap: LT={lt_f:.3f}x -> MT={mt_f:.3f}x -> ET={et_f:.3f}x -> RE={re_f:.3f}x; "
                f"ET_OT={et_ot:.3f} (AddScope={et_scope:.2f}x vs Ceil={et_ceil:.2f}x BMR)"
            ),
            "passed": passed,
        }
    ]


def test_flockhart_2021():
    records = run_checks()
    failed = [
        f"{rec['param_key']}={rec['model_value']:.4f} outside [{rec['ci_min']}, {rec['ci_max']}]"
        for rec in records
        if not rec["passed"]
    ]
    srecs = run_structural_checks()
    sfailed = [
        f"{s['constraint_id']} failed ({s['observed']})"
        for s in srecs
        if not s["passed"]
    ]
    assert not failed and not sfailed, "; ".join(failed + sfailed)
