"""Self-contained acute heat cardiovascular drift tests for Mulholland, Yoder & Wingo (2023)."""
from pathlib import Path
from typing import Any, Dict, List
import yaml

from wob_physio import MODALITY_SHARES, load_global_model

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def _sim(model, *, pw: float, posture: float, tc: float, ts: float, bv: float) -> Dict[str, float]:
    model.resetAll()
    model["UseFickVO2max"] = 1.0
    model["posture_upright"] = float(posture)
    model["T_core_C"] = float(tc)
    model["T_skin_C"] = float(ts)
    model["BV_scale"] = float(bv)
    model["UseSegmentPowers"] = 1.0
    model["GlobalPower"] = 0.0
    for seg, sh in MODALITY_SHARES["rowing"].items():
        model[f"P_{seg}"] = float(pw) * float(sh)
    for seg in ("legs", "lower_back", "upper_back", "arms"):
        for pool in ("Slow", "Fast"):
            model[f"M_{seg}_{pool}_shortening_fraction"] = 0.20
    model.simulate(0.0, 6.0, 25)
    return {
        "HR": float(model["HR"]),
        "SV": float(model["H_SV_mL"]),
        "Q": float(model["H_Q_L_min"]),
    }


def _evaluate(data: Dict[str, Any], r=None) -> Dict[str, float]:
    proto = data["protocol"]
    model = load_global_model() if r is None else r
    t15 = _sim(
        model,
        pw=proto["workload_w"],
        posture=proto["posture_upright"],
        tc=proto["t_core_15min_c"],
        ts=proto["t_skin_15min_c"],
        bv=proto["bv_15min"],
    )
    t105 = _sim(
        model,
        pw=proto["workload_w"],
        posture=proto["posture_upright"],
        tc=proto["t_core_105min_c"],
        ts=proto["t_skin_105min_c"],
        bv=proto["bv_105min"],
    )
    return {
        "heat_drift_sv_pct_change": 100.0 * (t105["SV"] / t15["SV"] - 1.0),
        "heat_drift_hr_pct_change": 100.0 * (t105["HR"] / t15["HR"] - 1.0),
        "q_pct": 100.0 * (t105["Q"] / t15["Q"] - 1.0),
    }


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    obs = _evaluate(data, r=r)
    records: List[Dict[str, Any]] = []
    for pkey in ("heat_drift_sv_pct_change", "heat_drift_hr_pct_change"):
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
    passed = (
        obs["heat_drift_sv_pct_change"] < -10.0
        and obs["heat_drift_hr_pct_change"] > 10.0
        and abs(obs["q_pct"]) < 5.0
    )
    sc = data["structural_constraints"][0]
    return [{
        "paper_id": data["paper_id"],
        "doi": data["doi"],
        "human_verified": bool(data["human_verified"]),
        "constraint_id": sc["id"],
        "rule": sc["rule"],
        "criterion": sc["criterion"],
        "observed": (
            f"15->105 min heat drift: SV={obs['heat_drift_sv_pct_change']:+.1f}%, "
            f"HR={obs['heat_drift_hr_pct_change']:+.1f}%, Q={obs['q_pct']:+.2f}%"
        ),
        "passed": passed,
    }]


def test_mulholland_2023():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]" for x in recs if not x["passed"]]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)
