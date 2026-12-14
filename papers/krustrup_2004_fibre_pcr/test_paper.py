"""Replay the same constant-power bout for all biopsy windows."""
from pathlib import Path

import numpy as np
import yaml
from scipy.optimize import brentq

from wob_physio.model import SEGMENTS, load_global_model
from wob_physio.training import MODALITY_SHARES


def _replay(r, protocol):
    shares = MODALITY_SHARES["cycling"]
    times = protocol["biopsy_min"]
    r.resetAll()
    limit = min(r[f"M_{seg}_EffectiveMaxPower"] / share for seg, share in shares.items() if share)
    selections = ["time", "total_VO2_flux"]
    if not r._compressed:
        selections.extend(["M_legs_Slow_PCr", "M_legs_Fast_PCr"])

    def start(watts):
        r.resetAll()
        r["GlobalPower"] = 0.0
        r["UseSegmentPowers"] = 1.0
        for seg in SEGMENTS:
            r[f"P_{seg}"] = watts * shares[seg]
        return np.asarray(r.simulate(0, times[1], 2, selections))

    target = protocol["vo2_fraction"] * start(limit)[-1, 1]
    watts = brentq(lambda w: start(w)[-1, 1] - target, 0.0, limit)
    initial, three = start(watts)
    if not np.isclose(three[1], target, rtol=1e-4):
        raise ValueError("Cannot match the cycling VO2 target at three minutes")
    six = np.asarray(r.simulate(times[1], times[2], 2, selections))[-1]
    end = np.asarray(r.simulate(times[2], times[3], 2, selections))[-1]
    return watts, np.stack([initial, three, six, end])


def run_checks(r=None):
    data = yaml.safe_load(Path(__file__).with_name("numbers.yaml").read_text())
    protocol = data["protocol"]
    watts, rows = _replay(load_global_model() if r is None else r, protocol)
    losses = -np.diff(rows[:, 2:], axis=0) * protocol["cell_water_l_per_kg_dry"]
    values = {
        "slow_loss_0_3": losses[0, 0] if losses.size else None,
        "fast_loss_0_3": losses[0, 1] if losses.size else None,
        "slow_loss_3_6": losses[1, 0] if losses.size else None,
        "fast_loss_3_6": losses[1, 1] if losses.size else None,
        "vo2_rise_3_6": rows[2, 1] - rows[1, 1],
    }
    records = []
    for key, value in values.items():
        spec = data["parameters"][key]
        mean, error = spec["reported_value"], spec["reported_error"]
        lo, hi = round(mean - error, 2), round(mean + error, 2)
        records.append({
            "paper_id": data["paper_id"], "doi": data["doi"],
            "human_verified": data["human_verified"],
            "param_key": key, "model_param": f"{key} at {watts:.2f} W",
            "model_value": float(value) if value is not None else None, "reported_value": mean, "reported_se": None,
            "unit": spec["unit"], "description": protocol["source"],
            "ci_min": lo, "ci_max": hi, "passed": bool(value is not None and lo <= value <= hi),
        })
    return records


def run_structural_checks(r=None):
    data = yaml.safe_load(Path(__file__).with_name("numbers.yaml").read_text())
    _, rows = _replay(load_global_model() if r is None else r, data["protocol"])
    rates = -np.diff(rows[:, 2:], axis=0) / np.diff(rows[:, 0])[:, None]
    return [{
        "paper_id": data["paper_id"], "doi": data["doi"],
        "human_verified": data["human_verified"],
        "constraint_id": "late_pcr_drift_slows",
        "rule": "Both early loss rates exceed the absolute 6-20 min drift rate in each pool",
        "criterion": "Early depletion followed by slower late drift",
        "observed": f"PCr loss rates (mM/min), slow and fast: {rates.round(4).tolist()}" if rates.size else "No fibre-specific PCr histories",
        "passed": bool(rates.size and np.all(np.abs(rates[2]) < np.minimum(rates[0], rates[1]))),
    }]
