"""Check activation shares and between-phenotype ATPase scaling."""
from math import hypot
from pathlib import Path

import yaml

from wob_physio.model import load_global_model


def run_checks(r=None):
    data = yaml.safe_load(Path(__file__).with_name("numbers.yaml").read_text())
    if r is None:
        r = load_global_model()
    r.resetAll()
    r["GlobalPower"] = 0
    r["M_legs_UseDirectDrive"] = 1
    records = []
    rates = {}
    for pool, spec in data["parameters"].items():
        r[f"M_legs_u_{pool.lower()}_direct"] = 1
        prefix = f"M_legs_{pool}_"
        r[f"[{prefix}Ca]"] = 0.1  # saturating for explicit calcium models
        pump = r[prefix + "J_pump_ATP"]
        myosin = r[prefix + "J_ATPase"] - r[prefix + "J_basal"]
        rates[pool] = {"am": myosin, "sr": pump}
        active = myosin + pump
        value = 100 * pump / active
        mean, sem = spec["bdm_intercept_pct"], spec["bdm_sem_pct"]
        lo, hi = mean - 1.96 * sem, mean + 1.96 * sem
        records.append({
            "paper_id": data["paper_id"], "doi": data["doi"],
            "human_verified": data["human_verified"],
            "param_key": f"{pool}_activation_share", "model_param": prefix + "J_pump_ATP / active ATP",
            "description": f"Fig. 5 BDM intercept, type {spec['type']}", "unit": "%",
            "model_value": value, "reported_value": mean, "reported_se": sem,
            "ci_min": lo, "ci_max": hi, "passed": lo <= value <= hi,
        })
    slow, fast = data["parameters"]["Slow"], data["parameters"]["Fast"]
    for component, flux in (("am", "J_myosin"), ("sr", "J_pump_ATP")):
        mean = fast[component] / slow[component]
        sem = mean * hypot(fast[component + "_sem"] / fast[component],
                           slow[component + "_sem"] / slow[component])
        lo, hi = mean - 1.96 * sem, mean + 1.96 * sem
        denominator = rates["Slow"][component]
        value = rates["Fast"][component] / denominator if denominator > 0 else None
        records.append({
            "paper_id": data["paper_id"], "doi": data["doi"],
            "human_verified": data["human_verified"],
            "param_key": f"{component}_IIA_over_I", "model_param": f"{flux} IIA/I",
            "description": f"Table 2 {component.upper()} ATPase IIA/I", "unit": "dimensionless",
            "model_value": value, "reported_value": mean, "reported_se": sem,
            "ci_min": lo, "ci_max": hi, "passed": value is not None and lo <= value <= hi,
        })
    return records
