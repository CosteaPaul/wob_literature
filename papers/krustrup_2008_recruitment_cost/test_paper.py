"""Calibrate only on control and predict the recruitment-shifted condition."""
from pathlib import Path

import yaml
from scipy.stats import t

from wob_physio.acute import contraction_atp_rate
from wob_physio.model import load_global_model


def run_checks(r=None):
    data = yaml.safe_load(Path(__file__).with_name("numbers.yaml").read_text())
    protocol, params = data["protocol"], data["parameters"]
    energy = (load_global_model() if r is None else r)["ATP_J_per_mmol"]
    duration = protocol["duration_s"]
    power = protocol["external_W"] + protocol["estimated_internal_W"]
    control = params["control"]["atp_mmol"]
    shifted = params["shifted"]
    nonwork = control * energy / duration - power
    predicted = duration * contraction_atp_rate(
        tension_cost_w=nonwork, positive_work_w=power, atp_j_per_mmol=energy)
    mean, sem = shifted["atp_mmol"], shifted["sem_mmol"]
    margin = float(t.ppf(0.975, protocol["n"] - 1)) * sem
    common = {"paper_id": data["paper_id"], "doi": data["doi"],
              "human_verified": data["human_verified"], "unit": "mmol ATP"}
    return [
        {**common, "param_key": "shifted_total", "model_param": "total ATP",
         "description": "Shifted arm marginal group mean, conditional on control",
         "model_value": predicted, "reported_value": mean, "reported_se": sem,
         "ci_min": mean - margin, "ci_max": mean + margin,
         "passed": bool(abs(predicted - mean) <= margin)},
        {**common, "param_key": "paired_increase", "model_param": "shifted minus control",
         "description": "Positive paired contrast at matched load and cadence",
         "model_value": predicted - control, "reported_value": mean - control,
         "reported_se": None, "passed": bool(predicted - control > 1e-9)},
    ]
