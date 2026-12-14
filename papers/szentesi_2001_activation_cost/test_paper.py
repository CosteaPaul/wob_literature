"""Compare the resolved activation fraction with the BDM intercept."""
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
    for pool, spec in data["parameters"].items():
        if r._compressed:
            r["M_legs_alpha_slow"] = float(pool == "Slow")
            r["M_legs_u_direct"] = 1
            prefix = "M_legs_Whole_"
        else:
            r[f"M_legs_u_{pool.lower()}_direct"] = 1
            prefix = f"M_legs_{pool}_"
        r[f"[{prefix}Ca]"] = 0.1  # saturating for explicit calcium models
        pump = r[prefix + "J_pump_ATP"]
        active = r[prefix + "J_ATPase"] - r[prefix + "J_basal"] + pump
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
    return records
