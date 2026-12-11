"""Validation tests for Saner et al. (2020, J Physiol, PMC7217042) sleep restriction & MyoPS.

Tests whether the adaptation model captures the -19% suppression of myofibrillar
protein synthesis (MyoPS) after 5 nights of 4 h sleep restriction (1.24 vs 1.53 %/d)
and its complete rescue by 3 HIIE sessions (1.61 %/d).
"""
from pathlib import Path
from typing import Any, Dict, List
import yaml

from wob_physio.model import load_adaptation_model
from wob_physio.training import TrainingProgram, simulate_training_program

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def _simulate_group(group_cfg: Dict[str, Any], cohort: str):
    prog = TrainingProgram.from_dict(group_cfg)
    return simulate_training_program(prog, cohort=cohort)


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    cohort = data.get("cohort_baseline", {}).get("category", "recreationally_active")
    progs = data["training_programs"]
    r_adapt = load_adaptation_model()
    available = set(r_adapt.getGlobalParameterIds()) | set(r_adapt.getFloatingSpeciesIds())
    assert "MyoPS_rel" in available, (
        "Model does not expose the integrated myofibrillar protein synthesis observable"
    )

    results = [
        simulate_training_program(
            TrainingProgram.from_dict(progs[name]), r_adapt=r_adapt,
            cohort=cohort, tracked_keys=("MyoPS_rel",),
        )
        for name in ("NS_8h", "SR_4h", "SR_EX_4h_HIIE")
    ]

    st_ns, st_sr, st_srex = (res["final_state"] for res in results)

    ns_val = float(st_ns["MyoPS_rel"])
    assert ns_val > 0, "Normal-sleep MyoPS must be positive"
    sr_ratio = float(st_sr["MyoPS_rel"]) / ns_val
    srex_ratio = float(st_srex["MyoPS_rel"]) / ns_val

    observed_map = {
        "sr_vs_ns_myops_ratio": sr_ratio,
        "sr_ex_vs_ns_myops_ratio": srex_ratio,
    }

    records: List[Dict[str, Any]] = []
    for pkey, obs_val in observed_map.items():
        spec = data["parameters"][pkey]
        lo, hi = float(spec["confidence_interval"][0]), float(spec["confidence_interval"][1])
        records.append({
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "param_key": pkey,
            "model_param": spec["model_params"][0],
            "model_value": obs_val,
            "unit": spec["unit"],
            "reported_value": spec["reported_value"],
            "reported_se": spec["reported_se"],
            "ci_min": lo,
            "ci_max": hi,
            "passed": lo <= obs_val <= hi,
            "description": spec["description"],
        })
    return records


def run_structural_checks(r=None) -> List[Dict[str, Any]]:
    recs = {x["param_key"]: x["model_value"] for x in run_checks(r=r)}
    sr_r = recs["sr_vs_ns_myops_ratio"]
    srex_r = recs["sr_ex_vs_ns_myops_ratio"]
    passed = (sr_r < 0.92) and (srex_r > 0.95)
    return [
        {
            "paper_id": load_numbers()["paper_id"],
            "doi": load_numbers()["doi"],
            "human_verified": bool(load_numbers()["human_verified"]),
            "constraint_id": load_numbers()["structural_constraints"][0]["id"],
            "rule": load_numbers()["structural_constraints"][0]["rule"],
            "criterion": load_numbers()["structural_constraints"][0]["criterion"],
            "observed": f"MyoPS ratios vs NS: SR={sr_r:.3f}, SR+EX={srex_r:.3f}",
            "passed": passed,
        }
    ]


def test_saner_2020():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]" for x in recs if not x["passed"]]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)


def test_sleep_opportunity_reaches_model():
    progs = load_numbers()["training_programs"]
    assert _simulate_group(progs["NS_8h"], "recreationally_active")["final_state"]["sleep_opportunity_h"] == 8.0
    assert _simulate_group(progs["SR_4h"], "recreationally_active")["final_state"]["sleep_opportunity_h"] == 4.0
