"""Self-contained literature validation for sahlin_1987_step_phosphates_lactate."""
from pathlib import Path
from typing import Any, Dict, List
import numpy as np
import yaml

try:
    from wob_physio.model import load_global_model
except ImportError:
    from utils.model import load_global_model

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def _record(data: Dict[str, Any], pkey: str, mparam: str, val: float, spec: Dict[str, Any]) -> Dict[str, Any]:
    lo, hi = float(spec["confidence_interval"][0]), float(spec["confidence_interval"][1])
    passed = lo <= val <= hi
    return {
        "paper_id": data["paper_id"],
        "doi": data["doi"],
        "human_verified": bool(data["human_verified"]),
        "param_key": pkey,
        "model_param": mparam,
        "model_value": float(val),
        "unit": spec["unit"],
        "reported_value": spec["reported_value"],
        "reported_se": spec["reported_se"],
        "ci_min": lo,
        "ci_max": hi,
        "passed": passed,
        "description": spec["description"],
    }


def _fiber_weighted(r, slow_id: str, fast_id: str) -> float:
    alpha = float(r["M_legs_alpha_slow"]) if "M_legs_alpha_slow" in r.getGlobalParameterIds() else 0.50
    return alpha * float(r[slow_id]) + (1.0 - alpha) * float(r[fast_id])


def _sim_incremental(r, proto: Dict[str, Any]) -> Dict[str, float]:
    """Run Sahlin et al. (1987) sequential 40% -> 75% -> 100% VO2max protocol + 5 min recovery."""
    r.resetAll()
    pi0 = _fiber_weighted(r, "M_legs_Slow_Pi", "M_legs_Fast_Pi")

    t = 0.0
    dt_trans = float(proto.get("transition_min", 0.75))
    dur40 = float(proto.get("dur_40_min", 10.0))
    dur75 = float(proto.get("dur_75_min", 10.0))
    dur100 = float(proto.get("dur_100_min", 4.8))
    dur_post = float(proto.get("post_recovery_min", 5.0))

    # Stage 1: 40% VO2max (10 min)
    r["GlobalPower"] = float(proto["power_40_w"])
    r.simulate(t, t + dur40, 81)
    t += dur40
    out = {
        "pcr_40pct_mM": float(r["M_legs_PCr_total"]),
        "delta_pi_40pct_mM": _fiber_weighted(r, "M_legs_Slow_Pi", "M_legs_Fast_Pi") - pi0,
        "muscle_lac_40pct_mM": float(r["M_legs_Lac_intra"]),
        "blood_lac_40pct_mM": float(r["B_lactate"]),
    }

    # 30-60 s transition between stages (biopsy taken at ~10 s)
    r["GlobalPower"] = 0.0
    r.simulate(t, t + dt_trans, 11)
    t += dt_trans

    # Stage 2: 75% VO2max (10 min; capillary blood lactate sampled at 9 min)
    r["GlobalPower"] = float(proto["power_75_w"])
    r.simulate(t, t + 9.0, 73)
    out["blood_lac_75pct_9min_mM"] = float(r["B_lactate"])
    r.simulate(t + 9.0, t + dur75, 11)
    t += dur75
    out["pcr_75pct_mM"] = float(r["M_legs_PCr_total"])
    out["delta_pi_75pct_mM"] = _fiber_weighted(r, "M_legs_Slow_Pi", "M_legs_Fast_Pi") - pi0
    out["muscle_lac_75pct_mM"] = float(r["M_legs_Lac_intra"])

    # 30-60 s transition between stages
    r["GlobalPower"] = 0.0
    r.simulate(t, t + dt_trans, 11)
    t += dt_trans

    # Stage 3: 100% VO2max to fatigue (4.8 min)
    r["GlobalPower"] = float(proto["power_100_w"])
    r.simulate(t, t + dur100, 61)
    t += dur100
    out["pcr_100pct_mM"] = float(r["M_legs_PCr_total"])
    out["atp_100pct_mM"] = _fiber_weighted(r, "M_legs_Slow_ATP", "M_legs_Fast_ATP")
    out["delta_pi_100pct_mM"] = _fiber_weighted(r, "M_legs_Slow_Pi", "M_legs_Fast_Pi") - pi0
    out["muscle_lac_100pct_mM"] = float(r["M_legs_Lac_intra"])

    # 5 min post-fatigue recovery for peak capillary blood lactate
    r["GlobalPower"] = 0.0
    r.simulate(t, t + dur_post, 41)
    out["blood_lac_post5min_mM"] = float(r["B_lactate"])

    r.resetAll()
    return out


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    if r is None:
        r = load_global_model()
    else:
        r.resetAll()

    obs = _sim_incremental(r, data["protocol"])
    params = data["parameters"]
    records = [
        _record(data, pkey, spec["model_params"][0], obs[pkey], spec)
        for pkey, spec in params.items()
    ]
    return records


def run_structural_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    if r is None:
        r = load_global_model()
    else:
        r.resetAll()

    obs = _sim_incremental(r, data["protocol"])
    sc = data["structural_constraints"][0]
    pcr_mono = obs["pcr_40pct_mM"] > obs["pcr_75pct_mM"] > obs["pcr_100pct_mM"]
    lac_m_mono = obs["muscle_lac_40pct_mM"] < obs["muscle_lac_75pct_mM"] < obs["muscle_lac_100pct_mM"]
    lac_b_mono = obs["blood_lac_40pct_mM"] < obs["blood_lac_75pct_9min_mM"] < obs["blood_lac_post5min_mM"]
    passed = pcr_mono and lac_m_mono and lac_b_mono
    return [{
        "paper_id": data["paper_id"],
        "doi": data["doi"],
        "human_verified": bool(data["human_verified"]),
        "constraint_id": sc["id"],
        "rule": sc["rule"],
        "criterion": sc["criterion"],
        "observed": (
            f"PCr: {obs['pcr_40pct_mM']:.2f} -> {obs['pcr_75pct_mM']:.2f} -> {obs['pcr_100pct_mM']:.2f} mM; "
            f"Lac_m: {obs['muscle_lac_40pct_mM']:.2f} -> {obs['muscle_lac_75pct_mM']:.2f} -> {obs['muscle_lac_100pct_mM']:.2f} mM; "
            f"Lac_b: {obs['blood_lac_40pct_mM']:.2f} -> {obs['blood_lac_75pct_9min_mM']:.2f} -> {obs['blood_lac_post5min_mM']:.2f} mM"
        ),
        "passed": passed,
    }]


def test_sahlin_1987():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [
        f"{x['param_key']}={x['model_value']:.4g} {x['unit']} outside [{x['ci_min']}, {x['ci_max']}]"
        for x in recs if not x["passed"]
    ]
    sfailed = [
        f"{s['constraint_id']} failed ({s['observed']})"
        for s in srecs if not s["passed"]
    ]
    assert not failed and not sfailed, "; ".join(failed + sfailed)
