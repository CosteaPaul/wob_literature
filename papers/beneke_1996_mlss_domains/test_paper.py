"""Self-contained literature tests for Beneke & von Duvillard (1996)."""
from pathlib import Path
import os
from typing import Any, Dict, List
import yaml

from utils.model import load_global_model

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def run_checks(r=None) -> List[Dict[str, Any]]:
    """Validate the physiology parameters; the optional rowing checks run separately."""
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

    return results


def run_rowing_checks(sports_root: Path) -> None:
    """Run the optional MuJoCo checks against an explicitly supplied sports repository."""
    import pandas as pd
    from utils.model import simulate_stroke_fatigue
    from utils.myo_rowing import RowingController, athlete_force_ceiling, build_rowing_model

    data = load_numbers()
    rowing_cache: dict = {}
    for proto_name, proto in data["protocols"].items():
        athlete_rel = proto["athlete"]
        if athlete_rel in rowing_cache:
            model, servos, info, caps = rowing_cache[athlete_rel]
        else:
            model, servos, info = build_rowing_model(athlete=str(sports_root / athlete_rel))
            caps = athlete_force_ceiling(model, info)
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


def test_beneke_1996():
    run_checks()


def test_beneke_1996_rowing():
    import pytest

    sports_root = os.environ.get("WOB_SPORTS_ROOT")
    if not sports_root:
        pytest.skip("Optional MuJoCo test requires WOB_SPORTS_ROOT")
    run_rowing_checks(Path(sports_root))
