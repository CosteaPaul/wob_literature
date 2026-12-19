"""Self-contained stroke volume surge/plateau & blood volume tests for Schierbauer et al. (2021)."""
from pathlib import Path
from typing import Any, Dict, List
import yaml

from wob_physio import MODALITY_SHARES, load_global_model

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def _sim_stage(model, power_w: float, *, sv_scale: float, mito_scale: float, hb: float, bv: float, hr_max: float) -> Dict[str, float]:
    model.resetAll()
    model["UseFickVO2max"] = 1.0
    model["posture_upright"] = 0.65
    model["H_SV_scale"] = float(sv_scale)
    model["H_HR_max"] = float(hr_max)
    model["Hb_conc"] = float(hb)
    model["BV_scale"] = float(bv)
    model["athlete_mito_scale"] = float(mito_scale)
    model["UseSegmentPowers"] = 1.0
    model["GlobalPower"] = 0.0
    for seg, sh in MODALITY_SHARES["cycling"].items():
        model[f"P_{seg}"] = float(power_w) * float(sh)
    sf = 0.35 if power_w > 0.0 else 0.0
    for seg in ("legs", "lower_back", "upper_back", "arms"):
        for pool in ("Slow", "Fast"):
            model[f"M_{seg}_{pool}_shortening_fraction"] = sf
    model.simulate(0.0, 5.0, 21)
    return {
        "HR": float(model["HR"]),
        "SV": float(model["H_SV_mL"]),
        "Q": float(model["H_Q_L_min"]),
        "VO2": float(model["total_VO2_flux"]),
    }


def _evaluate(data: Dict[str, Any], r=None) -> Dict[str, float]:
    proto = data["protocol"]
    model = load_global_model() if r is None else r
    sv_sc = float(proto["trained_sv_scale"])
    m_sc = float(proto["trained_mito_scale"])
    hr_m = float(proto["hr_max_bpm"])

    rest = _sim_stage(model, 0.0, sv_scale=sv_sc, mito_scale=m_sc, hb=proto["hb_rest_g_dl"], bv=1.0, hr_max=hr_m)
    sub = _sim_stage(model, 175.0, sv_scale=sv_sc, mito_scale=m_sc, hb=proto["hb_submax_g_dl"], bv=proto["bv_submax_scale"], hr_max=hr_m)
    mx = _sim_stage(model, 300.0, sv_scale=sv_sc, mito_scale=m_sc, hb=proto["hb_max_g_dl"], bv=proto["bv_max_scale"], hr_max=hr_m)

    # +1 L (+16.7%) blood volume sensitivity of maximal Fick cardiac output
    model.resetAll()
    model["UseFickVO2max"] = 1.0
    model["H_SV_scale"] = sv_sc
    model["H_HR_max"] = hr_m
    model["BV_scale"] = 1.0
    qmax_base = float(model["SV_max_base"]) * sv_sc * float(model["H_f_bv"]) * hr_m / 1000.0
    model["BV_scale"] = 1.167
    qmax_plus1L = float(model["SV_max_base"]) * sv_sc * float(model["H_f_bv"]) * hr_m / 1000.0

    return {
        "seated_rest_sv_ml": rest["SV"],
        "submax_to_rest_sv_fold": sub["SV"] / rest["SV"],
        "max_to_submax_sv_fold": mx["SV"] / sub["SV"],
        "bv_1L_expansion_qmax_gain_l_min": qmax_plus1L - qmax_base,
    }


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    obs = _evaluate(data, r=r)
    records: List[Dict[str, Any]] = []
    for pkey, val in obs.items():
        spec = data["parameters"][pkey]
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
        obs["submax_to_rest_sv_fold"] > 1.35
        and 0.88 <= obs["max_to_submax_sv_fold"] <= 1.06
        and obs["bv_1L_expansion_qmax_gain_l_min"] > 2.0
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
            f"SV_rest={obs['seated_rest_sv_ml']:.1f} mL, surge={obs['submax_to_rest_sv_fold']:.2f}x, "
            f"plateau={obs['max_to_submax_sv_fold']:.2f}x, +1L BV dQmax={obs['bv_1L_expansion_qmax_gain_l_min']:+.2f} L/min"
        ),
        "passed": passed,
    }]


def test_schierbauer_2021():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]" for x in recs if not x["passed"]]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)
