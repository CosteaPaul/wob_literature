"""Self-contained relative-humidity evaporative cooling cardiovascular tests for Che Muhamed et al. (2016)."""
from pathlib import Path
from typing import Any, Dict, List
import yaml

from wob_physio import MODALITY_SHARES, load_global_model

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def _sim_rh(model, proto: Dict[str, Any], tc: float, ts: float) -> Dict[str, float]:
    model.resetAll()
    model["UseFickVO2max"] = 1.0
    model["posture_upright"] = float(proto["posture_upright"])
    model["H_SV_scale"] = float(proto["trained_sv_scale"])
    model["athlete_mito_scale"] = float(proto["trained_mito_scale"])
    model["BV_scale"] = float(proto["bv_60min_equal_sweat"])
    model["T_core_C"] = float(tc)
    model["T_skin_C"] = float(ts)
    model["UseSegmentPowers"] = 1.0
    model["GlobalPower"] = 0.0
    for seg, sh in MODALITY_SHARES["rowing"].items():
        model[f"P_{seg}"] = float(proto["workload_w"]) * float(sh)
    for seg in ("legs", "lower_back", "upper_back", "arms"):
        for pool in ("Slow", "Fast"):
            model[f"M_{seg}_{pool}_shortening_fraction"] = 0.35
    model.simulate(0.0, 6.0, 25)
    return {
        "HR": float(model["HR"]),
        "SV": float(model["H_SV_mL"]),
        "Q": float(model["H_Q_L_min"]),
    }


def _evaluate(data: Dict[str, Any], r=None) -> Dict[str, float]:
    proto = data["protocol"]
    model = load_global_model() if r is None else r
    r23 = _sim_rh(model, proto, proto["rh23_t_core_c"], proto["rh23_t_skin_c"])
    r52 = _sim_rh(model, proto, proto["rh52_t_core_c"], proto["rh52_t_skin_c"])
    r71 = _sim_rh(model, proto, proto["rh71_t_core_c"], proto["rh71_t_skin_c"])
    return {
        "rh71_vs_rh23_sv_pct_drop": 100.0 * (r71["SV"] / r23["SV"] - 1.0),
        "rh71_vs_rh23_hr_rise_bpm": r71["HR"] - r23["HR"],
        "sv_23": r23["SV"],
        "sv_52": r52["SV"],
        "sv_71": r71["SV"],
        "hr_23": r23["HR"],
        "hr_52": r52["HR"],
        "hr_71": r71["HR"],
        "q_pct": 100.0 * (r71["Q"] / r23["Q"] - 1.0),
    }


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    obs = _evaluate(data, r=r)
    records: List[Dict[str, Any]] = []
    for pkey in ("rh71_vs_rh23_sv_pct_drop", "rh71_vs_rh23_hr_rise_bpm"):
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
        obs["sv_71"] < obs["sv_52"] < obs["sv_23"]
        and obs["hr_71"] > obs["hr_52"] > obs["hr_23"]
        and abs(obs["q_pct"]) < 3.0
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
            f"23->52->71% RH: SV={obs['sv_23']:.1f}->{obs['sv_52']:.1f}->{obs['sv_71']:.1f} mL "
            f"({obs['rh71_vs_rh23_sv_pct_drop']:+.1f}%), "
            f"HR={obs['hr_23']:.1f}->{obs['hr_52']:.1f}->{obs['hr_71']:.1f} bpm "
            f"({obs['rh71_vs_rh23_hr_rise_bpm']:+.1f} bpm), Q={obs['q_pct']:+.2f}%"
        ),
        "passed": passed,
    }]


def test_che_muhamed_2016():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]" for x in recs if not x["passed"]]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)
