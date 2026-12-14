"""Compare resting leg phosphate ratios with healthy thigh MRS means."""
from pathlib import Path

import yaml

from wob_physio.model import load_global_model


def run_checks(r=None):
    data = yaml.safe_load(Path(__file__).with_name("numbers.yaml").read_text())
    if r is None:
        r = load_global_model()
    r.resetAll()
    records = []
    for key, spec in data["parameters"].items():
        numerator, denominator = (f"M_legs_{name}_total" for name in key.split("/"))
        value = float(r[numerator] / r[denominator])
        lo, hi = spec["range_of_means"]
        records.append({
            "paper_id": data["paper_id"], "doi": data["doi"], "human_verified": data["human_verified"],
            "param_key": key, "model_param": f"{numerator} / {denominator}",
            "description": "Resting thigh ratio, Table 2 range of study means", "unit": "ratio",
            "model_value": value, "reported_value": spec["reported_value"],
            "reported_se": spec["reported_se"], "passed": lo <= value <= hi,
        })
    return records
