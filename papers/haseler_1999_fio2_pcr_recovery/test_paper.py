"""Self-contained literature validation for haseler_1999_fio2_pcr_recovery."""
from pathlib import Path
from typing import Any, Dict, List
import numpy as np
import yaml

try:
    from wob_physio.model import load_global_model
except ImportError:
    from utils.model import load_global_model

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def _record(data: Dict[str, Any], pkey: str, mparam: str, val: float, spec: Dict[str, Any]) -> Dict[str, Any]:
    lo, hi = float(spec["confidence_interval"][0]), float(spec["confidence_interval"][1])
    passed = lo <= val <= hi
    assert passed, (
        f"[{data['paper_id']}] {pkey} ({mparam})={val:.4g} {spec['unit']} outside [{lo}, {hi}] "
        f"(reported {spec['reported_value']} +/- {spec['reported_se']})"
    )
    return {
        "paper_id": data["paper_id"],
        "doi": data["doi"],
        "human_verified": bool(data["human_verified"]),
        "param_key": pkey,
        "model_param": mparam,
        "model_value": float(val),
        "unit": spec["unit"],
        "reported_value": spec["reported_value"],
        "reported_se": spec["reported_se"],
        "ci_min": lo,
        "ci_max": hi,
        "passed": passed,
        "description": spec["description"],
    }

def _measure_passive_tau_s(r, fio2_mod: float, mito_scale: float, pcr_init: float) -> float:
    r.resetAll()
    r["GlobalPower"] = 0.0
    r["FiO2_mod"] = float(fio2_mod)
    r["M_legs_mito_scale"] = float(mito_scale)
    pcr_rest = float(r["[M_legs_Whole_PCr]"])
    cr_rest = float(r["[M_legs_Whole_Cr]"])
    pi_rest = float(r["[M_legs_Whole_Pi]"])
    atp_rest = float(r["[M_legs_Whole_ATP]"])
    keq = float(r["M_legs_Whole_k_ck_f"]) / float(r["M_legs_Whole_k_ck_r"])
    dpcr = pcr_rest - float(pcr_init)
    cr_0 = cr_rest + dpcr
    pi_0 = pi_rest + dpcr
    adp_0 = (atp_rest * cr_0) / (keq * float(pcr_init))

    r["[M_legs_Whole_PCr]"] = float(pcr_init)
    r["[M_legs_Whole_Cr]"] = float(cr_0)
    r["[M_legs_Whole_Pi]"] = float(pi_0)
    r["[M_legs_Whole_ADP]"] = float(adp_0)
    r["M_legs_Whole_PDHa"] = 0.95  # Immediately following 5-min submaximal exercise

    r.timeCourseSelections = ["time", "[M_legs_Whole_PCr]"]
    sim = np.asarray(r.simulate(0.0, 3.5, 421), dtype=float)
    t_s = sim[:, 0] * 60.0
    pcr_t = sim[:, 1]
    target = float(pcr_init) + (1.0 - np.exp(-1.0)) * (pcr_rest - float(pcr_init))
    return float(np.interp(target, pcr_t, t_s))


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    if r is None:
        r = load_global_model()
    else:
        r.resetAll()

    params = data["parameters"]
    proto = data["protocol"]
    records = [_record(data, "O2_sat_normox", "O2_sat_normox", float(r["O2_sat_normox"]), params["O2_sat_normox"])]

    ms = float(proto["trained_mito_scale"])
    pcr0 = float(proto["post_exercise_pcr_mM"])
    fmap = proto["fio2_mod_map"]

    tau_hyp = _measure_passive_tau_s(r, fmap["hyperoxia"], ms, pcr0)
    tau_nor = _measure_passive_tau_s(r, fmap["normoxia"], ms, pcr0)
    tau_lox = _measure_passive_tau_s(r, fmap["hypoxia"], ms, pcr0)

    records.append(_record(data, "tau_pcr_hyperoxia_s", params["tau_pcr_hyperoxia_s"]["model_params"][0], tau_hyp, params["tau_pcr_hyperoxia_s"]))
    records.append(_record(data, "tau_pcr_normoxia_s", params["tau_pcr_normoxia_s"]["model_params"][0], tau_nor, params["tau_pcr_normoxia_s"]))
    records.append(_record(data, "tau_pcr_hypoxia_s", params["tau_pcr_hypoxia_s"]["model_params"][0], tau_lox, params["tau_pcr_hypoxia_s"]))
    r.resetAll()
    return records


def run_structural_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    if r is None:
        r = load_global_model()
    else:
        r.resetAll()
    proto = data["protocol"]
    ms = float(proto["trained_mito_scale"])
    pcr0 = float(proto["post_exercise_pcr_mM"])
    fmap = proto["fio2_mod_map"]
    tau_hyp = _measure_passive_tau_s(r, fmap["hyperoxia"], ms, pcr0)
    tau_nor = _measure_passive_tau_s(r, fmap["normoxia"], ms, pcr0)
    tau_lox = _measure_passive_tau_s(r, fmap["hypoxia"], ms, pcr0)
    sc = data["structural_constraints"][0]
    passed = tau_hyp < tau_nor < tau_lox
    assert passed, f"Expected tau_hyperox < tau_normox < tau_hypox, got {tau_hyp:.1f}, {tau_nor:.1f}, {tau_lox:.1f} s"
    r.resetAll()
    return [{
        "paper_id": data["paper_id"],
        "doi": data["doi"],
        "human_verified": bool(data["human_verified"]),
        "constraint_id": sc["id"],
        "rule": sc["rule"],
        "criterion": sc["criterion"],
        "observed": f"tau_PCr: hyperoxia={tau_hyp:.1f}s < normoxia={tau_nor:.1f}s < hypoxia={tau_lox:.1f}s",
        "passed": passed,
    }]


def test_haseler_1999():
    run_checks()
    run_structural_checks()
