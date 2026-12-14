"""Self-contained literature tests for Bogdanis et al. (1995)."""
from pathlib import Path
from typing import Any, Dict, List
import yaml

from utils.model import load_global_model

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def run_checks(r=None) -> List[Dict[str, Any]]:
    """Validate sprint PCr depletion, Pi accumulation, and 90s post-sprint PCr recovery."""
    data = load_numbers()
    if r is None:
        r = load_global_model()
    else:
        r.resetAll()

    results: List[Dict[str, Any]] = []
    params = data["parameters"]

    for key in ("v_mito_unit", "V_gly_max", "Ki_lac_gly", "Ki_Pi", "Ki_H"):
        spec = params[key]
        lo, hi = float(spec["confidence_interval"][0]), float(spec["confidence_interval"][1])
        for mp in ([f"M_Whole_{key}"] if r._compressed else spec["model_params"]):
            val = float(r[mp])
            passed = lo <= val <= hi
            assert passed, f"[bogdanis_1995_sprint_recovery] {mp}={val:.3f} outside [{lo}, {hi}]"
            results.append({
                "paper_id": data["paper_id"],
                "doi": data["doi"],
                "human_verified": bool(data["human_verified"]),
                "param_key": key,
                "model_param": mp,
                "model_value": val,
                "unit": spec["unit"],
                "reported_value": spec["reported_value"],
                "reported_se": spec["reported_se"],
                "ci_min": lo,
                "ci_max": hi,
                "passed": passed,
                "description": spec["description"],
            })

    # Dynamic sprint + 90s recovery protocol
    if r._compressed:
        raise NotImplementedError("Sprint Pi contrast requires simultaneous slow and fast fibre histories")
    proto = data["protocol"]
    pcr0 = float(r["[M_Fast_PCr]"])
    r.GlobalPower = float(proto["sprint_power_w"])
    t_sprint = float(proto["sprint_duration_min"])
    r.simulate(0, t_sprint, 25)

    pcr_sprint = float(r["[M_Fast_PCr]"])
    pi_fast = float(r["[M_Fast_Pi]"])
    pi_slow = float(r["[M_Slow_Pi]"])

    assert pcr_sprint <= float(proto["max_end_sprint_fast_pcr_frac"]) * pcr0
    assert pi_fast >= float(proto["min_end_sprint_fast_pi_mM"])
    assert (pi_fast - pi_slow) >= float(proto["min_fast_over_slow_pi_diff_mM"])

    r.GlobalPower = float(proto["rest_power_w"])
    t_rest = float(proto["rest_duration_min"])
    r.simulate(t_sprint, t_sprint + t_rest, 30)
    pcr_rec = float(r["[M_Fast_PCr]"])
    rec_frac = (pcr_rec - pcr_sprint) / max(pcr0 - pcr_sprint, 1e-6)
    lo_rec, hi_rec = float(proto["pcr_recovery_frac_after_90s_ci"][0]), float(proto["pcr_recovery_frac_after_90s_ci"][1])
    assert lo_rec <= rec_frac <= hi_rec, (
        f"[bogdanis_1995_sprint_recovery] Fast PCr recovery fraction={rec_frac:.3f} outside [{lo_rec}, {hi_rec}]"
    )
    results.append({
        "paper_id": data["paper_id"],
        "doi": data["doi"],
        "human_verified": bool(data["human_verified"]),
        "param_key": "PCr_90s_recovery_fraction",
        "model_param": "Dynamic: (PCr_90s - PCr_sprint) / (PCr_0 - PCr_sprint)",
        "model_value": rec_frac,
        "unit": "fraction",
        "reported_value": 0.56,
        "reported_se": 0.05,
        "ci_min": lo_rec,
        "ci_max": hi_rec,
        "passed": True,
        "description": "Fraction of depleted Fast-pool PCr resynthesized after 90s recovery",
    })
    return results


def test_bogdanis_1995():
    run_checks()
