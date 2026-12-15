"""Forward replay of the maximal isometric arm of the experiment."""
from pathlib import Path

import numpy as np
import yaml
from scipy.optimize import curve_fit

from wob_physio.model import load_global_model


def _pcr_response(seconds, amplitude, tau):
    return 100 - amplitude * (1 - np.exp(-seconds / tau))


def run_checks(r=None):
    data = yaml.safe_load(Path(__file__).with_name("numbers.yaml").read_text())
    protocol = data["protocol"]
    model = load_global_model() if r is None else r
    model.resetAll()
    model["GlobalPower"] = 0
    model["M_legs_UseDirectDrive"] = 1
    pcr = model["M_legs_PCr_total"]
    pi = model["M_legs_Pi_total"]
    period = protocol["contraction_s"] + protocol["rest_s"]
    forces, pcr_pct, pi_pct, seconds = [], [], [], []
    for i in range(protocol["repetitions"]):
        start = i * period / 60
        end = start + protocol["contraction_s"] / 60
        model["M_legs_u_slow_direct"] = 1
        model["M_legs_u_fast_direct"] = 1
        force = model.simulate(start, end, 31, ["M_legs_Force_norm"])
        forces.append(np.trapezoid(np.asarray(force)[:, 0], dx=1 / 30))
        seconds.append(end * 60)
        pcr_pct.append(100 * model["M_legs_PCr_total"] / pcr)
        pi_pct.append(100 * model["M_legs_Pi_total"] / pi)
        if i + 1 < protocol["repetitions"]:
            model["M_legs_u_slow_direct"] = 0
            model["M_legs_u_fast_direct"] = 0
            model.simulate(end, (i + 1) * period / 60, 2)

    count = protocol["plateau_s"] // period
    (amplitude, tau), _ = curve_fit(
        _pcr_response, seconds, pcr_pct, p0=(100 - min(pcr_pct), period),
        bounds=([0, 1e-6], [100, np.inf]),
    )
    outcomes = {
        "plateau_force": ("M_legs_Force_norm", protocol["initial_force_N"] * np.mean(forces[-count:])),
        "end_pcr": ("M_legs_PCr_total", np.mean(pcr_pct[-count:])),
        "end_pi": ("M_legs_Pi_total", np.mean(pi_pct[-count:])),
        "pcr_tau": ("M_legs_PCr_total", tau),
        "pcr_amplitude": ("M_legs_PCr_total", amplitude),
    }
    records = []
    for key, (symbol, value) in outcomes.items():
        spec = data["parameters"][key]
        records.append({
            "paper_id": data["paper_id"], "doi": data["doi"], "human_verified": data["human_verified"],
            "param_key": key, "model_param": symbol, "description": "Maximal isometric trial, both fibre populations",
            "unit": spec["unit"], "model_value": value, "reported_value": spec["reported_value"],
            "reported_se": None, "passed": bool(abs(value - spec["reported_value"]) <= spec["spread"]),
        })
    return records
