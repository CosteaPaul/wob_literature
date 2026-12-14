"""Compare marginal cost per unit force-time at the measured movement speed."""
from pathlib import Path

import yaml

from wob_physio.acute import contraction_atp_rate
from wob_physio.model import load_global_model


def run_checks(r=None):
    data = yaml.safe_load(Path(__file__).with_name("numbers.yaml").read_text())
    protocol, params = data["protocol"], data["parameters"]
    energy = (load_global_model() if r is None else r)["ATP_J_per_mmol"]
    iso = params["isometric"]["slope_J_per_Ns"]
    speed = protocol["excursion_m"] / protocol["duration_s"]
    records = []
    for mode, velocity in (("shortening", speed), ("lengthening", -speed)):
        slope = energy * contraction_atp_rate(
            tension_cost_w=iso, positive_work_w=max(0, velocity), atp_j_per_mmol=energy)
        observed = params[mode]["slope_J_per_Ns"]
        if mode == "shortening":
            passed = abs(slope - observed) < abs(iso - observed)
            criterion = "Closer to shortening slope than force-only prediction"
        else:
            passed = slope < iso
            criterion = "Lengthening slope below isometric slope"
        records.append({
            "paper_id": data["paper_id"], "doi": data["doi"], "human_verified": data["human_verified"],
            "param_key": mode, "model_param": "chemical energy / FTI",
            "description": criterion, "unit": "J/(N s)", "model_value": slope,
            "reported_value": observed, "reported_se": None, "passed": bool(passed),
        })
    return records
