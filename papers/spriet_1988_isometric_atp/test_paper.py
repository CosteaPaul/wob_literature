"""Compare isometric ATP turnover at equal accumulated contraction time."""
from pathlib import Path

import numpy as np
import yaml

from wob_physio.model import load_global_model


def _turnover(model, protocol, intermittent):
    model.resetAll()
    model["GlobalPower"] = 0
    model["M_legs_UseDirectDrive"] = 1
    model["M_legs_UseLocalO2"] = 1
    model["M_legs_O2_avail"] = 0
    active_s = protocol["first_biopsy_active_s"]
    on = protocol["intermittent_on_s"] if intermittent else active_s
    off = protocol["intermittent_off_s"]
    reps = round(active_s / on)
    if not np.isclose(reps * on, active_s):
        raise ValueError("Biopsy must follow a whole number of contractions")
    share = model["M_legs_slow_area_fraction"]
    selections = ["time", "M_legs_Slow_J_myosin", "M_legs_Slow_J_pump_ATP",
                  "M_legs_Fast_J_myosin", "M_legs_Fast_J_pump_ATP"]
    time = total = 0.0
    for i in range(reps):
        for drive, seconds in ((1, on), (0, off)):
            if not drive and i == reps - 1:
                break
            model["M_legs_u_slow_direct"] = drive
            model["M_legs_u_fast_direct"] = drive
            end = time + seconds / 60
            trace = np.asarray(model.simulate(time, end, 1 + round(seconds * 20), selections))
            total += np.trapezoid(share * trace[:, 1:3].sum(axis=1) + (1 - share) * trace[:, 3:5].sum(axis=1), trace[:, 0])
            time = end
    return total * protocol["assumed_cell_water_L_per_kg_dry"] / active_s


def run_checks(r=None):
    data = yaml.safe_load(Path(__file__).with_name("numbers.yaml").read_text())
    model = load_global_model() if r is None else r
    records = []
    for key, spec in data["parameters"].items():
        value = float(_turnover(model, data["protocol"], key == "intermittent"))
        records.append({
            "paper_id": data["paper_id"], "doi": data["doi"], "human_verified": data["human_verified"],
            "param_key": key, "model_param": "area-weighted J_myosin + J_pump_ATP",
            "description": "Active ATP turnover to first biopsy", "unit": "mmol/kg dry/s active",
            "model_value": value, "reported_value": spec["turnover"], "reported_se": None,
            "passed": abs(value - spec["turnover"]) <= spec["spread"],
        })
    return records
