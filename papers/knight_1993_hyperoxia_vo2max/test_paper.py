"""Self-contained acute hyperoxia/hypoxia VO2max tests for Knight et al. (1993)."""
from pathlib import Path
from typing import Any, Dict, List
import yaml

from wob_physio import MODALITY_SHARES, load_global_model, measure_acute_vo2max

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def _evaluate(data: Dict[str, Any], r=None) -> Dict[str, float]:
    proto = data["protocol"]
    model = load_global_model() if r is None else r
    shares = MODALITY_SHARES["cycling"]

    nor = measure_acute_vo2max(model=model, shares=shares, fio2_mod=float(proto["fio2_mod_normoxia"]))
    hyp = measure_acute_vo2max(model=model, shares=shares, fio2_mod=float(proto["fio2_mod_hyperoxia"]))
    lox = measure_acute_vo2max(model=model, shares=shares, fio2_mod=float(proto["fio2_mod_hypoxia"]))

    return {
        "hyperoxia_o2_delivery_fold": float(hyp["central_o2_cap_l_min"]) / float(nor["central_o2_cap_l_min"]),
        "hyperoxia_vo2max_fold": float(hyp["vo2_max_l_min"]) / float(nor["vo2_max_l_min"]),
        "hypoxia_vo2max_fold": float(lox["vo2_max_l_min"]) / float(nor["vo2_max_l_min"]),
    }


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    obs = _evaluate(data, r=r)
    records: List[Dict[str, Any]] = []
    for pkey in ("hyperoxia_o2_delivery_fold", "hyperoxia_vo2max_fold"):
        spec = data["parameters"][pkey]
        val = obs[pkey]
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
    lox = obs["hypoxia_vo2max_fold"]
    hyp = obs["hyperoxia_vo2max_fold"]
    deliv = obs["hyperoxia_o2_delivery_fold"]
    passed = (lox < 1.0 < hyp) and (hyp <= deliv + 1e-6)
    sc = data["structural_constraints"][0]
    return [{
        "paper_id": data["paper_id"],
        "doi": data["doi"],
        "human_verified": bool(data["human_verified"]),
        "constraint_id": sc["id"],
        "rule": sc["rule"],
        "criterion": sc["criterion"],
        "observed": f"VO2max: hypox={lox:.3f}x < 1.000x < hyperox={hyp:.3f}x (O2 delivery={deliv:.3f}x)",
        "passed": passed,
    }]


def test_knight_1993():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]" for x in recs if not x["passed"]]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)
