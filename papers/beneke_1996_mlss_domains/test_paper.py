"""Self-contained literature tests for Beneke & von Duvillard (1996)."""
from pathlib import Path
from typing import Any, Dict, List
import pandas as pd
import yaml

from utils.model import load_global_model

try:
    from utils.model import simulate_stroke_fatigue
    from utils.myo_rowing import RowingController, athlete_force_ceiling, build_rowing_model
    _HAS_BIOMECH = True
except ImportError:
    _HAS_BIOMECH = False

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def run_checks(r=None, rowing_cache: dict = None) -> List[Dict[str, Any]]:
    """Validate rowing MLSS parameters, sub-MLSS steady state, and supramaximal Rate-48 blow-up."""
    data = load_numbers()
    if r is None:
        r = load_global_model()
    else:
        r.resetAll()

    results: List[Dict[str, Any]] = []
    params = data["parameters"]

    for key in ("MaxPower_rowing", "Km_sys_lac", "HR_max", "HR_rest"):
        spec = params[key]
        lo, hi = float(spec["confidence_interval"][0]), float(spec["confidence_interval"][1])
        for mp in spec["model_params"]:
            val = float(r[mp])
            passed = lo <= val <= hi
            assert passed, f"[beneke_1996_mlss_domains] {mp}={val:.3f} outside [{lo}, {hi}]"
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

    if not _HAS_BIOMECH:
        return results

    for proto_name, proto in data["protocols"].items():
        athlete_rel = proto["athlete"]
        if rowing_cache is not None and athlete_rel in rowing_cache:
            model, servos, info, caps = rowing_cache[athlete_rel]
        else:
            model, servos, info = build_rowing_model(athlete=str(ROOT / athlete_rel))
            caps = athlete_force_ceiling(model, info)
            if rowing_cache is not None:
                rowing_cache[athlete_rel] = (model, servos, info, caps)

        ctl = RowingController(
            model,
            servos,
            info,
            rate_spm=float(proto["rate_spm"]),
            n_strokes=3,
            leg_activation=float(proto["leg_activation"]),
            min_recovery_s=0.60,
        )
        df = pd.DataFrame(simulate_stroke_fatigue(ctl, info, caps, n_strokes=int(proto["n_strokes"])))
        for chk in proto["checks"]:
            row = df[(df["stroke"] == int(chk["stroke"])) & (df["segment_key"] == chk["segment"])].iloc[0]
            val = float(row[chk["metric"]])
            lo, hi = float(chk["ci"][0]), float(chk["ci"][1])
            passed = lo <= val <= hi
            assert passed, (
                f"[beneke_1996_mlss_domains::{proto_name}] Stroke {chk['stroke']} {chk['metric']}={val:.2f} "
                f"outside [{lo}, {hi}]"
            )
    return results


def test_beneke_1996():
    run_checks()
