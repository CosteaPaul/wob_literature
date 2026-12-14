"""Self-contained literature tests for BioNumbers (Milo et al., 2010)."""
from pathlib import Path
from typing import Any, Dict, List
import yaml

from utils.model import load_global_model

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def run_checks(r=None) -> List[Dict[str, Any]]:
    """Validate general human cellular & physiological baseline parameters from BioNumbers."""
    data = load_numbers()
    if r is None:
        r = load_global_model()
    else:
        r.resetAll()

    results: List[Dict[str, Any]] = []
    params = data["parameters"]

    for key, spec in params.items():
        if r._compressed and key in ("k_sig_S", "k_sig_F"):
            # These are internal slopes of the paired recruitment law, not measurements.
            continue
        lo, hi = float(spec["confidence_interval"][0]), float(spec["confidence_interval"][1])
        targets = spec["model_params"]
        if r._compressed:
            targets = dict.fromkeys(p.replace("M_Slow_", "M_Whole_").replace("M_Fast_", "M_Whole_") for p in targets)
        for mp in targets:
            val = float(r[mp])
            passed = lo <= val <= hi
            assert passed, f"[bionumbers_milo_2010] {mp}={val:.4g} outside [{lo}, {hi}]"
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

    # Verify glycolytic ADP threshold is strictly higher than mitochondrial ADP affinity
    for pool in (("Whole",) if r._compressed else ("Slow", "Fast")):
        assert float(r[f"M_{pool}_Km_ADP_gly"]) > float(r[f"M_{pool}_Km_ADP"])

    # Verify segment power shares sum to whole-body M_MaxPower
    seg_sum = sum(float(r[f"M_{s}_MaxPower"]) for s in ("legs", "lower_back", "upper_back", "arms"))
    assert abs(seg_sum - float(r["M_MaxPower"])) < 1e-6
    return results


def test_bionumbers_2010():
    run_checks()
