"""Validation tests for Cardinale et al. (2021, J Appl Physiol) / Gejl et al. (2017, MSSE).

Tests whether the adaptation model captures the decoupling in elite endurance athletes
completing 4 weeks of intensified training: mitochondrial content (+11% CS), VO2max (+5%),
and 30-min TT power (+5%) increase while permeabilized-fiber mitochondrial respiration
temporarily drops ~20% in initial recovery.
"""
from pathlib import Path
from typing import Any, Dict, List
import yaml

from utils.training import TrainingProgram, simulate_training_program

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def _simulate_cardinale(data: Dict[str, Any]):
    cohort_cfg = data.get("cohort_baseline", {})
    prog = TrainingProgram.from_dict(data["training_program"])
    return simulate_training_program(
        prog,
        cohort=cohort_cfg.get("category", "elite"),
        initial_state=cohort_cfg.get("overrides") or None,
    )


def run_checks(r=None) -> List[Dict[str, Any]]:
    """Evaluate Cardinale et al. (2021) / Gejl et al. (2017) 4-wk elite intensified block."""
    data = load_numbers()
    res = _simulate_cardinale(data)
    init = res["initial_state"]
    snap_4wk, snap_rec = res["phase_snapshots"]

    aero_cap_fold = float(snap_4wk["legs_AeroCap"]) / float(init["legs_AeroCap"])
    vv_mito_fold = float(snap_4wk["legs_Vv_mito"]) / float(init["legs_Vv_mito"])
    vo2_fold = float(snap_4wk["VO2_max_scale"]) / float(init["VO2_max_scale"])
    pwr_fold = float(snap_rec["Maintained_Power_scale"]) / float(init["Maintained_Power_scale"])

    observed_map = {
        "post_4wk_permeabilized_fiber_mito_respiration_fold": aero_cap_fold,
        "post_4wk_vl_citrate_synthase_content_fold": vv_mito_fold,
        "post_4wk_vo2max_fold": vo2_fold,
        "post_4wk_tt30_power_fold": pwr_fold,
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
    res = _simulate_cardinale(data)
    init = res["initial_state"]
    snap_4wk, snap_rec = res["phase_snapshots"]

    aero_cap_fold = float(snap_4wk["legs_AeroCap"]) / float(init["legs_AeroCap"])
    vv_mito_fold = float(snap_4wk["legs_Vv_mito"]) / float(init["legs_Vv_mito"])
    vo2_fold = float(snap_4wk["VO2_max_scale"]) / float(init["VO2_max_scale"])
    pwr_fold = float(snap_rec["Maintained_Power_scale"]) / float(init["Maintained_Power_scale"])

    passed = (vv_mito_fold >= 1.03) and (aero_cap_fold <= 0.90)
    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": data["structural_constraints"][0]["id"],
            "rule": data["structural_constraints"][0]["rule"],
            "criterion": data["structural_constraints"][0]["criterion"],
            "observed": (
                f"Vv_mito={vv_mito_fold:.3f}x, AeroCap={aero_cap_fold:.3f}x, "
                f"VO2max={vo2_fold:.3f}x, TT30={pwr_fold:.3f}x"
            ),
            "passed": passed,
        }
    ]


def test_cardinale_2021():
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
