"""Self-contained acute bed-rest turnover & VO2max tests for Ferretti et al. (1997)."""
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
    proto = data["protocol"]
    model = load_global_model() if r is None else r
    shares = MODALITY_SHARES["cycling"]

    base_vo2 = measure_acute_vo2max(model=model, shares=shares, use_fick=True)["vo2_max_l_min"]

    # Biopsy and mid-femur NMR CSA were acquired on day 37 of head-down tilt bed rest.
    br37 = simulate_acute_turnover(
        model=model,
        days=float(proto["biopsy_days"]),
        day_protocols=[(1.0, BED_REST_STEPS)],
    )
    fin37 = br37["final_state"]

    # Continue the remaining bed-rest days to day 42 for post-bed-rest maximal cycling VO2max.
    rem_days = max(0.0, float(proto["bed_rest_days"]) - float(proto["biopsy_days"]))
    if rem_days > 0.0:
        br42 = simulate_acute_turnover(
            model=model,
            days=rem_days,
            day_protocols=[(1.0, BED_REST_STEPS)],
            initial_state=fin37,
        )
        fin42 = br42["final_state"]
    else:
        fin42 = fin37

    post_state = {
        **fin42,
        "H_SV_scale": float(proto["sv_fold"]),
        "Hb_conc": 14.5 * float(proto["hb_fold"]),
    }
    post_vo2 = measure_acute_vo2max(
        model=model, shares=shares, state=post_state, use_fick=True
    )["vo2_max_l_min"]

    return {
        "bedrest_37d_total_mito_fold": float(fin37["M_legs_V_mito_total"]),
        "bedrest_37d_muscle_csa_fold": float(fin37["M_legs_CSA_scale"]),
        "bedrest_37d_vv_mito_fold": float(fin37["M_legs_Vv_mito"]),
        "bedrest_42d_vo2max_fold": float(post_vo2) / float(base_vo2),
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
            "reported_se": spec["reported_se"],
            "ci_min": lo,
            "ci_max": hi,
            "passed": lo <= val <= hi,
            "description": spec["description"],
        })
    return records


def run_structural_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    obs = _evaluate(data, r=r)
    vo2_f = obs["bedrest_42d_vo2max_fold"]
    mito_f = obs["bedrest_37d_total_mito_fold"]
    csa_f = obs["bedrest_37d_muscle_csa_fold"]
    passed = (0.74 < vo2_f < 0.92) and (mito_f < 0.80) and (csa_f < 0.92)
    sc = data["structural_constraints"][0]
    return [{
        "paper_id": data["paper_id"],
        "doi": data["doi"],
        "human_verified": bool(data["human_verified"]),
        "constraint_id": sc["id"],
        "rule": sc["rule"],
        "criterion": sc["criterion"],
        "observed": f"37d biopsy / 42d bed rest: VO2max={vo2_f:.3f}x, V_mito={mito_f:.3f}x, CSA={csa_f:.3f}x",
        "passed": passed,
    }]


def test_ferretti_1997():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]" for x in recs if not x["passed"]]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)
