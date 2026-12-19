"""Self-contained 10-day heat acclimation cardiovascular tests for Lee et al. (2016)."""
from pathlib import Path
from typing import Any, Dict, List
import yaml

from wob_physio import MODALITY_SHARES, load_global_model

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def _sim(model, *, pw: float, posture: float, bv: float, tc: float, ts: float) -> Dict[str, float]:
    model.resetAll()
    model["UseFickVO2max"] = 1.0
    model["posture_upright"] = float(posture)
    model["BV_scale"] = float(bv)
    model["T_core_C"] = float(tc)
    model["T_skin_C"] = float(ts)
    model["UseSegmentPowers"] = 1.0
    model["GlobalPower"] = 0.0
    for seg, sh in MODALITY_SHARES["cycling"].items():
        model[f"P_{seg}"] = float(pw) * float(sh)
    sf = 0.35 if pw > 0.0 else 0.0
    for seg in ("legs", "lower_back", "upper_back", "arms"):
        for pool in ("Slow", "Fast"):
            model[f"M_{seg}_{pool}_shortening_fraction"] = sf
    model.simulate(0.0, 6.0, 25)
    return {
        "HR": float(model["HR"]),
        "HR_rest": float(model["H_HR_rest"]),
        "SV": float(model["H_SV_mL"]),
    }


def _evaluate(data: Dict[str, Any], r=None) -> Dict[str, float]:
    proto = data["protocol"]
    model = load_global_model() if r is None else r
    d1 = _sim(
        model,
        pw=proto["workload_w"],
        posture=proto["posture_upright"],
        bv=proto["day1_bv_scale"],
        tc=proto["day1_t_core_c"],
        ts=proto["day1_t_skin_c"],
    )
    d10 = _sim(
        model,
        pw=proto["workload_w"],
        posture=proto["posture_upright"],
        bv=proto["day10_bv_scale"],
        tc=proto["day10_t_core_c"],
        ts=proto["day10_t_skin_c"],
    )
    r1 = _sim(model, pw=0.0, posture=proto["posture_upright"], bv=1.00, tc=37.19, ts=33.5)
    r10 = _sim(model, pw=0.0, posture=proto["posture_upright"], bv=1.04, tc=36.93, ts=33.0)
    return {
        "heat_acclimation_exercise_hr_drop_bpm": d10["HR"] - d1["HR"],
        "heat_acclimation_sv_gain_pct": 100.0 * (d10["SV"] / d1["SV"] - 1.0),
        "hr_rest_d1": r1["HR_rest"],
        "hr_rest_d10": r10["HR_rest"],
    }


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    obs = _evaluate(data, r=r)
    records: List[Dict[str, Any]] = []
    for pkey in ("heat_acclimation_exercise_hr_drop_bpm", "heat_acclimation_sv_gain_pct"):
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
        obs["heat_acclimation_exercise_hr_drop_bpm"] < -7.0
        and obs["heat_acclimation_sv_gain_pct"] > 4.0
        and obs["hr_rest_d10"] < obs["hr_rest_d1"]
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
            f"10d heat acclimation: dHR_ex={obs['heat_acclimation_exercise_hr_drop_bpm']:+.1f} bpm, "
            f"SV={obs['heat_acclimation_sv_gain_pct']:+.1f}%, "
            f"HR_rest: {obs['hr_rest_d1']:.1f} -> {obs['hr_rest_d10']:.1f} bpm"
        ),
        "passed": passed,
    }]


def test_lee_2016():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]" for x in recs if not x["passed"]]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)
