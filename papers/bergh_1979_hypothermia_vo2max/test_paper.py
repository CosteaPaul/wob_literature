"""Self-contained hypothermia (core + muscle Q10) VO2max tests for Bergh & Ekblom (1979)."""
from pathlib import Path
from typing import Any, Dict, List
import yaml

from wob_physio import MODALITY_SHARES, load_global_model, measure_acute_vo2max

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def _evaluate(data: Dict[str, Any], r=None) -> Dict[str, float]:
    proto = data["protocol"]
    model = load_global_model() if r is None else r
    # Combined arm + leg exhaustive exercise (rowing whole-body shares)
    shares = MODALITY_SHARES["rowing"]
    t_norm = float(proto["t_norm_c"])
    t_cool = float(proto["t_cool_c"])
    t_loc = float(proto["t_local_cool_c"])
    dt_c = t_norm - t_cool

    norm = measure_acute_vo2max(
        model=model, shares=shares, use_fick=True, t_core_c=t_norm, t_muscle_c=t_norm
    )
    cool_wb = measure_acute_vo2max(
        model=model, shares=shares, use_fick=True, t_core_c=t_cool, t_muscle_c=t_cool
    )
    cool_muscle = measure_acute_vo2max(
        model=model, shares=shares, use_fick=True, t_core_c=t_norm, t_muscle_c=t_loc
    )

    vo2_drop_pct_per_c = 100.0 * (1.0 - cool_wb["vo2_max_l_min"] / norm["vo2_max_l_min"]) / dt_c
    hr_drop_bpm_per_c = (norm["hr_peak_bpm"] - cool_wb["hr_peak_bpm"]) / dt_c
    return {
        "vo2max_pct_drop_per_deg_c": float(vo2_drop_pct_per_c),
        "hr_max_bpm_drop_per_deg_c": float(hr_drop_bpm_per_c),
        "vo2_norm": float(norm["vo2_max_l_min"]),
        "vo2_cool_wb": float(cool_wb["vo2_max_l_min"]),
        "vo2_cool_muscle": float(cool_muscle["vo2_max_l_min"]),
        "hr_norm": float(norm["hr_peak_bpm"]),
        "hr_cool_wb": float(cool_wb["hr_peak_bpm"]),
    }


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    obs = _evaluate(data, r=r)
    records: List[Dict[str, Any]] = []
    for pkey in ("vo2max_pct_drop_per_deg_c", "hr_max_bpm_drop_per_deg_c"):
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
        obs["vo2_cool_wb"] < obs["vo2_norm"]
        and obs["vo2_cool_muscle"] < obs["vo2_norm"]
        and obs["hr_cool_wb"] < obs["hr_norm"] - 10.0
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
            f"VO2max: norm={obs['vo2_norm']:.3f}, wb_35C={obs['vo2_cool_wb']:.3f}, "
            f"muscle_30C={obs['vo2_cool_muscle']:.3f}; HR: {obs['hr_norm']:.1f} -> {obs['hr_cool_wb']:.1f}"
        ),
        "passed": passed,
    }]


def test_bergh_1979():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]" for x in recs if not x["passed"]]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)
