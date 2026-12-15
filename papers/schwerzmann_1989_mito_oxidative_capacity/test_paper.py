"""Self-contained structural & morphometric tests for Schwerzmann et al. (1989)."""
from pathlib import Path
from typing import Any, Dict, List
import numpy as np
import yaml

from utils.model import load_global_model

HERE = Path(__file__).resolve().parent
MUSCLE_MODULES = ("M", "M_legs", "M_lower_back", "M_upper_back", "M_arms")
POOLS = ("Slow", "Fast")


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def run_checks(r=None) -> List[Dict[str, Any]]:
    """Validate Schwerzmann et al. (1989) cross-muscle intrinsic mitochondrial invariance."""
    data = load_numbers()
    if r is None:
        r = load_global_model()
    else:
        r.resetAll()

    results: List[Dict[str, Any]] = []
    spec = data["parameters"]["intrinsic_mito_unit_rate"]
    lo, hi = float(spec["confidence_interval"][0]), float(spec["confidence_interval"][1])
    for mp in spec["model_params"]:
        val = float(r[mp])
        assert lo <= val <= hi, f"{mp}={val} outside [{lo}, {hi}]"
        results.append({
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "param_key": "intrinsic_mito_unit_rate",
            "model_param": mp,
            "model_value": val,
            "unit": spec["unit"],
            "reported_value": spec["reported_value"],
            "reported_se": spec["reported_se"],
            "ci_min": lo,
            "ci_max": hi,
            "passed": True,
            "description": spec["description"],
        })

    # Structural Rule: Intrinsic mitochondrial unit constants are strictly invariant across all muscles & pools,
    # and maximal mitochondrial ATP flux (J_mito_ATP / j_mito) is strictly proportional to N_mito.
    for const_name in ("v_mito_unit", "Km_ADP", "Km_Pi"):
        vals = [float(r[f"{m}_{p}_{const_name}"]) for m in MUSCLE_MODULES for p in POOLS]
        spread = float(np.max(vals) - np.min(vals))
        assert spread == 0.0, f"Intrinsic mito constant {const_name} varied across muscles (spread={spread})"

    r.resetAll()
    return results


def run_structural_checks(r=None) -> List[Dict[str, Any]]:
    """Return structured invariance records for Section 3 of REPORT.md."""
    data = load_numbers()
    if r is None:
        r = load_global_model()
    else:
        r.resetAll()

    vals_v = [float(r[f"{m}_{p}_v_mito_unit"]) for m in MUSCLE_MODULES for p in POOLS]
    vals_adp = [float(r[f"{m}_{p}_Km_ADP"]) for m in MUSCLE_MODULES for p in POOLS]
    vals_pi = [float(r[f"{m}_{p}_Km_Pi"]) for m in MUSCLE_MODULES for p in POOLS]
    max_spread = max(
        float(np.max(vals_v) - np.min(vals_v)),
        float(np.max(vals_adp) - np.min(vals_adp)),
        float(np.max(vals_pi) - np.min(vals_pi)),
    )

    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": "intrinsic_mito_unit_invariance_across_all_muscles",
            "rule": data["structural_constraints"][0]["rule"],
            "criterion": "Max spread across all 5 muscle modules == 0.0",
            "observed": f"spread = {max_spread:.4g} (v_mito={vals_v[0]}, Km_ADP={vals_adp[0]}, Km_Pi={vals_pi[0]})",
            "passed": max_spread == 0.0,
        },
    ]


def test_schwerzmann_1989():
    run_checks()
    run_structural_checks()
