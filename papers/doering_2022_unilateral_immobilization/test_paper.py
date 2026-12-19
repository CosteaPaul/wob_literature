"""Validation tests for Doering et al. (2022, PLOS ONE, DOI 10.1371/journal.pone.0273925)."""
from pathlib import Path
from typing import Any, Dict, List
import yaml

from wob_physio import (
    BED_REST_STEPS,
    MODALITY_SHARES,
    load_global_model,
    measure_acute_vo2max,
    simulate_acute_turnover,
)

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def _evaluate(data: Dict[str, Any], r=None) -> Dict[str, float]:
    days = float(data["protocol"]["immobilization_days"])
    model = load_global_model() if r is None else r
    shares = MODALITY_SHARES["cycling"]

    base_vo2 = measure_acute_vo2max(model=model, shares=shares, use_fick=True)["vo2_max_l_min"]
    unload = simulate_acute_turnover(
        model=model,
        days=days,
        day_protocols=[(1.0, BED_REST_STEPS)],
    )
    fin = unload["final_state"]
    post_vo2 = measure_acute_vo2max(model=model, shares=shares, state=fin, use_fick=True)["vo2_max_l_min"]

    csa_fold = float(fin["M_legs_CSA_scale"])
    vo2_fold = float(post_vo2) / float(base_vo2)
    return {
        "quad_csa_14d_fold": csa_fold,
        "vastus_csa_14d_fold": csa_fold,
        "vo2peak_14d_fold": vo2_fold,
    }


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    obs = _evaluate(data, r=r)
    records: List[Dict[str, Any]] = []
    for pkey, val in obs.items():
        spec = data["parameters"][pkey]
        lo, hi = float(spec["confidence_interval"][0]), float(spec["confidence_interval"][1])
        records.append({
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "param_key": pkey,
            "model_param": spec["model_params"][0],
            "model_value": val,
            "unit": spec["unit"],
            "reported_value": spec["reported_value"],
            "reported_se": spec.get("reported_se"),
            "ci_min": lo,
            "ci_max": hi,
            "passed": lo <= val <= hi,
            "description": spec["description"],
        })
    return records


def run_structural_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    obs = _evaluate(data, r=r)
    csa_f = obs["quad_csa_14d_fold"]
    vo2_f = obs["vo2peak_14d_fold"]
    passed = (csa_f < 0.95) and (vo2_f < 1.00) and (csa_f < vo2_f)
    sc = data["structural_constraints"][0]
    return [{
        "paper_id": data["paper_id"],
        "doi": data["doi"],
        "human_verified": bool(data["human_verified"]),
        "constraint_id": sc["id"],
        "rule": sc["rule"],
        "criterion": sc["criterion"],
        "observed": f"14d unloading: CSA={csa_f:.3f}x, VO2peak={vo2_f:.3f}x",
        "passed": passed,
    }]


def test_doering_2022_unilateral_immobilization():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]" for x in recs if not x["passed"]]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)
