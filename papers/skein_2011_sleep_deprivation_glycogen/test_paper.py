"""Validation tests for Skein et al. (2011, MSSE, PMID 21200339) sleep deprivation & glycogen.

Tests whether the adaptation model captures the -23.7% lower Day-2 pre-exercise muscle
glycogen (209 vs 274 mmol/kg dw) after 30 h of sleep deprivation following an 80-min
graded run + intermittent-sprint session.
"""
from pathlib import Path
from typing import Any, Dict, List
import yaml

from wob_physio.training import TrainingProgram, simulate_training_program

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def _simulate_trial(group_cfg: Dict[str, Any], cohort: str):
    prog = TrainingProgram.from_dict(group_cfg)
    return simulate_training_program(
        prog, cohort=cohort, tracked_keys=("Glycogen", "sleep_opportunity_h", "Sleep_duration_h")
    )


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    cohort = data.get("cohort_baseline", {}).get("category", "trained")
    progs = data["training_programs"]

    res_cont = _simulate_trial(progs["CONT_8h"], cohort)
    res_sdep = _simulate_trial(progs["SDEP_0h"], cohort)

    glyc_ratio = float(res_sdep["final_state"]["Glycogen"]) / max(1e-6, float(res_cont["final_state"]["Glycogen"]))

    observed_map = {
        "sdep_vs_cont_day2_glycogen_ratio": glyc_ratio,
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
    data = load_numbers()
    recs = {x["param_key"]: x["model_value"] for x in run_checks(r=r)}
    ratio = recs["sdep_vs_cont_day2_glycogen_ratio"]
    passed = ratio < 0.90
    return [
        {
            "paper_id": data["paper_id"],
            "doi": data["doi"],
            "human_verified": bool(data["human_verified"]),
            "constraint_id": data["structural_constraints"][0]["id"],
            "rule": data["structural_constraints"][0]["rule"],
            "criterion": data["structural_constraints"][0]["criterion"],
            "observed": f"Day-2 Glycogen ratio (SDEP2/CONT2) = {ratio:.3f}",
            "passed": passed,
        }
    ]


def test_skein_2011():
    recs = run_checks()
    srecs = run_structural_checks()
    failed = [f"{x['param_key']}={x['model_value']:.4f} outside [{x['ci_min']}, {x['ci_max']}]" for x in recs if not x["passed"]]
    sfailed = [f"{s['constraint_id']} failed ({s['observed']})" for s in srecs if not s["passed"]]
    assert not failed and not sfailed, "; ".join(failed + sfailed)


def test_sleep_and_glycogen_are_available():
    progs = load_numbers()["training_programs"]
    control = _simulate_trial(progs["CONT_8h"], "trained")["final_state"]
    deprived = _simulate_trial(progs["SDEP_0h"], "trained")["final_state"]
    assert control["sleep_opportunity_h"] == 8.0
    assert deprived["sleep_opportunity_h"] == 0.0
    assert control["Glycogen"] > 0 and deprived["Glycogen"] > 0
