"""Self-contained literature tests for Kemp, Meyerspeer, & Moser (2007)."""
from pathlib import Path
from typing import Any, Dict, List
import yaml

from utils.model import load_global_model

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def run_checks(r=None) -> List[Dict[str, Any]]:
    """Validate Kemp (2007) 31P-MRS phosphate concentrations, mitochondrial Km, and CK buffering."""
    data = load_numbers()
    if r is None:
        r = load_global_model()
    else:
        r.resetAll()

    results: List[Dict[str, Any]] = []
    params = data["parameters"]

    for key in ("ATP_0", "PCr_0", "Cr_0", "Pi_0", "ADP_0", "Km_ADP", "Km_Pi"):
        spec = params[key]
        lo, hi = float(spec["confidence_interval"][0]), float(spec["confidence_interval"][1])
        for mp in spec["model_params"]:
            val = float(r[mp])
            passed = lo <= val <= hi
            assert passed, (
                f"[kemp_2007_31p_mrs] {mp}={val:.4g} {spec['unit']} outside [{lo}, {hi}] "
                f"(reported {spec['reported_value']} +/- {spec['reported_se']})"
            )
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

    # Check CK forward/reverse ratio (k_ck_f / k_ck_r)
    ck_spec = params["CK_equilibrium_Keq"]
    lo_ck, hi_ck = float(ck_spec["confidence_interval"][0]), float(ck_spec["confidence_interval"][1])
    for pool in ("Slow", "Fast"):
        kf = float(r[f"M_{pool}_k_ck_f"])
        kr = float(r[f"M_{pool}_k_ck_r"])
        ratio = kf / kr
        passed = lo_ck <= ratio <= hi_ck
        assert passed, f"[kemp_2007_31p_mrs] {pool} k_ck_f/k_ck_r={ratio:.1f} outside [{lo_ck}, {hi_ck}]"
        results.append({
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "param_key": "CK_equilibrium_Keq",
            "model_param": f"M_{pool}_k_ck_f / M_{pool}_k_ck_r",
            "model_value": ratio,
            "unit": ck_spec["unit"],
            "reported_value": ck_spec["reported_value"],
            "reported_se": ck_spec["reported_se"],
            "ci_min": lo_ck,
            "ci_max": hi_ck,
            "passed": passed,
            "description": ck_spec["description"],
        })

    # Simulation check: Creatine Kinase ATP homeostasis and stoichiometric phosphate conservation
    proto = data["protocol"]
    r.GlobalPower = float(proto["submaximal_power_w"])
    selections = [f"[M_{pool}_{species}]" for pool in ("Slow", "Fast") for species in ("ATP", "Pi", "PCr")]
    trace = r.simulate(0, float(proto["duration_min"]), 50, selections)
    for offset in (0, 3):
        start, end = trace[0, offset:offset+3], trace[-1, offset:offset+3]
        assert abs(sum(end) - sum(start)) <= float(proto["max_phosphate_drift_mM"])
        assert end[0] >= float(proto["min_atp_retention_frac"]) * start[0]
    return results


def test_kemp_2007():
    run_checks()
