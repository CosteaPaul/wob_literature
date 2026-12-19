"""Self-contained orthostatic posture & leg venous pump tests for Diaz-Artiles et al. (2019)."""
from pathlib import Path
from typing import Any, Dict, List
import yaml

from wob_physio import MODALITY_SHARES, load_global_model

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def _sim_hr(model, power_w: float, posture_upright: float) -> float:
    model.resetAll()
    model["UseFickVO2max"] = 1.0
    model["posture_upright"] = float(posture_upright)
    model["UseSegmentPowers"] = 1.0
    model["GlobalPower"] = 0.0
    for seg, sh in MODALITY_SHARES["cycling"].items():
        model[f"P_{seg}"] = float(power_w) * float(sh)
    sf = 0.35 if power_w > 0.0 else 0.0
    for seg in ("legs", "lower_back", "upper_back", "arms"):
        for pool in ("Slow", "Fast"):
            model[f"M_{seg}_{pool}_shortening_fraction"] = sf
    model.simulate(0.0, 7.0, 29)
    return float(model["HR"])


def _evaluate(data: Dict[str, Any], r=None) -> Dict[str, float]:
    proto = data["protocol"]
    model = load_global_model() if r is None else r
    pos = proto["postures"]

    hr_hdt_0 = _sim_hr(model, 0.0, pos["hdt"])
    hr_moon_0 = _sim_hr(model, 0.0, pos["moon"])
    hr_mars_0 = _sim_hr(model, 0.0, pos["mars"])
    hr_up_0 = _sim_hr(model, 0.0, pos["upright"])

    dhr_50 = _sim_hr(model, 50.0, pos["upright"]) - _sim_hr(model, 50.0, pos["hdt"])
    dhr_75 = _sim_hr(model, 75.0, pos["upright"]) - _sim_hr(model, 75.0, pos["hdt"])
    dhr_100 = _sim_hr(model, 100.0, pos["upright"]) - _sim_hr(model, 100.0, pos["hdt"])

    return {
        "rest_upright_minus_hdt_hr_bpm": hr_up_0 - hr_hdt_0,
        "cycling_50w_upright_minus_hdt_hr_bpm": dhr_50,
        "exercise_mean_upright_minus_hdt_hr_bpm": (dhr_50 + dhr_75 + dhr_100) / 3.0,
        "hr_hdt_0": hr_hdt_0,
        "hr_moon_0": hr_moon_0,
        "hr_mars_0": hr_mars_0,
        "hr_up_0": hr_up_0,
        "dhr_100": dhr_100,
    }


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    obs = _evaluate(data, r=r)
    records: List[Dict[str, Any]] = []
    for pkey in (
        "rest_upright_minus_hdt_hr_bpm",
        "cycling_50w_upright_minus_hdt_hr_bpm",
        "exercise_mean_upright_minus_hdt_hr_bpm",
    ):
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
    dhr_rest = obs["rest_upright_minus_hdt_hr_bpm"]
    dhr_50 = obs["cycling_50w_upright_minus_hdt_hr_bpm"]
    dhr_100 = obs["dhr_100"]
    passed = (
        obs["hr_hdt_0"] < obs["hr_moon_0"] < obs["hr_mars_0"] < obs["hr_up_0"]
        and 0.0 < dhr_100 < dhr_50 < 0.5 * dhr_rest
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
            f"Rest HR: HDT={obs['hr_hdt_0']:.1f} < Moon={obs['hr_moon_0']:.1f} < "
            f"Mars={obs['hr_mars_0']:.1f} < Up={obs['hr_up_0']:.1f}; "
            f"dHR(Up-HDT): 0W={dhr_rest:+.1f}, 50W={dhr_50:+.1f}, 100W={dhr_100:+.1f}"
        ),
        "passed": passed,
    }]


def test_diaz_artiles_2019():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]" for x in recs if not x["passed"]]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)
