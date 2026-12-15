"""Self-contained literature validation for timmons_1998_dca_pdh_activation."""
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

def _run_ischemic_bout(r, dca: float, proto: Dict[str, Any]):
    r.resetAll()
    r["UseSegmentPowers"] = 1.0
    r["M_legs_UseLocalO2"] = 1.0
    r["M_legs_O2_avail"] = float(proto["ischemic_o2_avail"])
    r["M_legs_dca_pdh_mod"] = float(dca)
    for k in ("P_legs", "P_lower_back", "P_upper_back", "P_arms"):
        r[k] = 0.0
    r.simulate(0.0, 12.0, 50)
    share = r["M_legs_slow_area_fraction"]
    pdha_rest = share * r["M_legs_Slow_PDHa"] + (1 - share) * r["M_legs_Fast_PDHa"]
    pcr_0 = float(r["M_legs_PCr_total"])
    lac_0 = float(r["M_legs_Lac_intra"])

    r["P_legs"] = float(proto["leg_power_w"])
    t1 = float(proto["early_min"])
    t2 = float(proto["end_min"])
    r.simulate(0.0, t1, 61)
    dpcr_early = pcr_0 - float(r["M_legs_PCr_total"])
    dlac_early = float(r["M_legs_Lac_intra"]) - lac_0

    r.simulate(t1, t2, 101)
    dpcr_end = pcr_0 - float(r["M_legs_PCr_total"])
    dlac_end = float(r["M_legs_Lac_intra"]) - lac_0
    return pdha_rest, dpcr_early, dlac_early, dpcr_end, dlac_end


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    if r is None:
        r = load_global_model()
    else:
        r.resetAll()

    params = data["parameters"]
    proto = data["protocol"]
    records: List[Dict[str, Any]] = []
    for mp in params["PDHa_basal"]["model_params"]:
        records.append(_record(data, "PDHa_basal", mp, float(r[mp]), params["PDHa_basal"]))

    pdha_c, _, _, dpcr8_c, _ = _run_ischemic_bout(r, 0.0, proto)
    pdha_d, _, _, dpcr8_d, _ = _run_ischemic_bout(r, 1.0, proto)

    records.append(_record(data, "dca_resting_pdha_fold", params["dca_resting_pdha_fold"]["model_params"][0], pdha_d / max(1e-6, pdha_c), params["dca_resting_pdha_fold"]))
    records.append(_record(data, "exhaustion_8min_pcr_convergence_ratio", params["exhaustion_8min_pcr_convergence_ratio"]["model_params"][0], dpcr8_d / max(1e-6, dpcr8_c), params["exhaustion_8min_pcr_convergence_ratio"]))
    r.resetAll()
    return records


def run_structural_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    if r is None:
        r = load_global_model()
    else:
        r.resetAll()
    proto = data["protocol"]
    _, dpcr3_c, dlac3_c, dpcr8_c, _ = _run_ischemic_bout(r, 0.0, proto)
    _, dpcr3_d, dlac3_d, dpcr8_d, _ = _run_ischemic_bout(r, 1.0, proto)
    sc = data["structural_constraints"][0]
    passed = (dpcr3_d < 0.90 * dpcr3_c) and (dlac3_d < 0.85 * dlac3_c) and (abs(1.0 - dpcr8_d / dpcr8_c) < 0.12)
    assert passed, f"DCA early/late mismatch: early dPCr {dpcr3_c:.2f}->{dpcr3_d:.2f}, dLac {dlac3_c:.2f}->{dlac3_d:.2f}, 8m dPCr {dpcr8_c:.2f}->{dpcr8_d:.2f}"
    r.resetAll()
    return [{
        "paper_id": data["paper_id"],
        "doi": data["doi"],
        "human_verified": bool(data["human_verified"]),
        "constraint_id": sc["id"],
        "rule": sc["rule"],
        "criterion": sc["criterion"],
        "observed": f"Early dPCr {dpcr3_c:.2f}->{dpcr3_d:.2f} mM, dLac {dlac3_c:.2f}->{dlac3_d:.2f} mM; 8min dPCr {dpcr8_c:.2f} vs {dpcr8_d:.2f} mM",
        "passed": passed,
    }]


def test_timmons_1998():
    run_checks()
    run_structural_checks()
