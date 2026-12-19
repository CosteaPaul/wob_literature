"""Cross-sectional TEM mitochondrial content vs. OXPHOS & VO2max scaling tests for Larsen et al. (2012)."""
from pathlib import Path
from typing import Any, Dict, List
import numpy as np
import yaml

from wob_physio import MODALITY_SHARES, load_global_model, measure_acute_vo2max

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def _mito_state(v_scale: float, *, sv_scale: float = 1.0, cap_density: float = 1.0) -> Dict[str, float]:
    state: Dict[str, float] = {"H_SV_scale": float(sv_scale)}
    for seg in ("legs", "lower_back", "upper_back", "arms"):
        state[f"M_{seg}_Cap_density"] = float(cap_density)
        for pool in ("Slow", "Fast"):
            state[f"M_{seg}_{pool}_V_mito_scale"] = float(v_scale)
    return state


def _evaluate(data: Dict[str, Any], r=None) -> Dict[str, float]:
    proto = data["protocol"]
    model = load_global_model() if r is None else r
    shares = MODALITY_SHARES["cycling"]

    v_lo = float(proto["mito_scale_low"])
    v_hi = float(proto["mito_scale_high"])
    sv_lo = float(proto["sv_scale_low"])
    sv_hi = float(proto["sv_scale_high"])
    cap_lo = float(proto["cap_density_low"])
    cap_hi = float(proto["cap_density_high"])

    # 1. Cross-sectional sweep of V_mito at fixed central delivery -> OXPHOS linearity & isolated VO2max gain
    v_grid = np.linspace(v_lo, v_hi, 5)
    oxphos_dem: List[float] = []
    vo2_iso: List[float] = []
    ds_ratios: List[float] = []
    for vs in v_grid:
        res = measure_acute_vo2max(
            model=model,
            shares=shares,
            state=_mito_state(float(vs), sv_scale=1.0, cap_density=1.0),
            use_fick=True,
        )
        oxphos_dem.append(float(res["act_o2_demand_l_min"]))
        vo2_iso.append(float(res["vo2_max_l_min"]))
        ds_ratios.append(float(res["demand_to_supply_ratio"]))

    oxphos_r = float(np.corrcoef(v_grid, np.asarray(oxphos_dem, dtype=float))[0, 1])

    # 2. Realistic cross-sectional cohort extremes (sedentary 4% TEM / 30.6% fat -> elite 15% TEM / 4.2% fat)
    lean_kg = 65.0
    mass_low_fit = lean_kg / (1.0 - float(proto["fat_mass_max_pct"]) / 100.0)
    mass_high_fit = lean_kg / (1.0 - float(proto["fat_mass_min_pct"]) / 100.0)
    res_low = measure_acute_vo2max(
        model=model,
        shares=shares,
        state=_mito_state(v_lo, sv_scale=sv_lo, cap_density=cap_lo),
        use_fick=True,
        body_mass_kg=mass_low_fit,
    )
    res_high = measure_acute_vo2max(
        model=model,
        shares=shares,
        state=_mito_state(v_hi, sv_scale=sv_hi, cap_density=cap_hi),
        use_fick=True,
        body_mass_kg=mass_high_fit,
    )

    return {
        "cross_sectional_oxphos_vs_tem_r": oxphos_r,
        "cross_sectional_vo2peak_fold_span": (
            float(res_high["vo2_max_rel_ml_kg_min"]) / float(res_low["vo2_max_rel_ml_kg_min"])
        ),
        "isolated_mito_vo2max_elasticity": float(vo2_iso[-1]) / float(vo2_iso[0]),
        "ds_low": float(ds_ratios[0]),
        "ds_high": float(ds_ratios[-1]),
    }


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    obs = _evaluate(data, r=r)
    records: List[Dict[str, Any]] = []
    for pkey in (
        "cross_sectional_oxphos_vs_tem_r",
        "cross_sectional_vo2peak_fold_span",
        "isolated_mito_vo2max_elasticity",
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
    passed = (
        obs["cross_sectional_oxphos_vs_tem_r"] > 0.90
        and obs["isolated_mito_vo2max_elasticity"] < 2.2
        and obs["ds_high"] > obs["ds_low"] * 2.0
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
            f"OXPHOS r={obs['cross_sectional_oxphos_vs_tem_r']:.3f}, "
            f"cohort VO2max span={obs['cross_sectional_vo2peak_fold_span']:.2f}x, "
            f"isolated mito VO2max={obs['isolated_mito_vo2max_elasticity']:.2f}x, "
            f"D/S ratio: {obs['ds_low']:.2f} -> {obs['ds_high']:.2f}"
        ),
        "passed": passed,
    }]


def test_larsen_2012():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]" for x in recs if not x["passed"]]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)
