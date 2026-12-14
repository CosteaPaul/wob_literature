"""Compare normalized uptake without assuming that the model has a Vmax."""
from pathlib import Path

import yaml

from wob_physio.model import load_global_model


def _rate_at(r, pool, pca):
    r[f"[M_legs_{pool}_Ca]"] = 10 ** (3 - pca)
    return float(r[f"M_legs_{pool}_J_SERCA"])


def _hill_ratio(spec, pca, reference, offset):
    half = spec["pca50"] + offset * spec["pca50_sem"]
    slope = spec["hill"] - offset * spec["hill_sem"]
    return (1 + 10 ** (slope * (reference - half))) / (1 + 10 ** (slope * (pca - half)))


def run_checks(r=None):
    data = yaml.safe_load(Path(__file__).with_name("numbers.yaml").read_text())
    if r is None:
        r = load_global_model()
    r.resetAll()
    r["GlobalPower"] = 0.0
    reference = data["protocol"]["reference_pca"]
    records = []
    for pool, spec in data["parameters"].items():
        cell = "Whole" if r._compressed else pool
        if r._compressed:
            r["M_legs_alpha_slow"] = float(pool == "Slow")
        r[f"[M_legs_{cell}_ATP]"] = data["protocol"]["atp_mM"]
        reference_rate = _rate_at(r, cell, reference)
        if r["UseReducedActivation"]:
            # No explicit uptake: neither a normalized curve nor refill time exists.
            content = spec["endogenous_mmol_per_l_fibre"]
            seconds, margin = spec["reload_s"], 1.96 * spec["reload_sem_s"]
            rate = _rate_at(r, cell, data["protocol"]["reload_pca"])
            value = rate * r[f"M_legs_{cell}_water_fraction"] / 60
            lo, hi = content / (seconds + margin), content / (seconds - margin)
            records.append({
                "paper_id": data["paper_id"], "doi": data["doi"],
                "human_verified": data["human_verified"],
                "param_key": f"{pool}_reload_rate", "model_param": f"{pool} explicit uptake",
                "description": "Figure 4, reduced actuator cannot represent SR refill",
                "unit": "mmol/L fibre/s", "model_value": value,
                "reported_value": content / seconds, "reported_se": None,
                "ci_min": lo, "ci_max": hi, "passed": lo <= value <= hi,
            })
            continue
        for pca in data["protocol"]["probe_pca"]:
            value = _rate_at(r, pool, pca) / reference_rate
            lo, mean, hi = (_hill_ratio(spec, pca, reference, z) for z in (-1.96, 0, 1.96))
            records.append({
                "paper_id": data["paper_id"], "doi": data["doi"],
                "human_verified": data["human_verified"],
                "param_key": f"{pool}_pca_{pca}", "model_param": f"{pool} SERCA at pCa {pca}",
                "description": spec["source"], "unit": f"fraction of uptake at pCa {reference}",
                "model_value": value, "reported_value": mean, "reported_se": None,
                "ci_min": lo, "ci_max": hi, "passed": lo <= value <= hi,
            })
        pca = data["protocol"]["reload_pca"]
        rate = _rate_at(r, pool, pca) * r[f"M_legs_{pool}_water_fraction"] / 60
        seconds = spec["endogenous_mmol_per_l_fibre"] / rate
        mean, margin = spec["reload_s"], 1.96 * spec["reload_sem_s"]
        records.append({
            "paper_id": data["paper_id"], "doi": data["doi"],
            "human_verified": data["human_verified"],
            "param_key": f"{pool}_reload_s", "model_param": f"{pool} reload at pCa {pca}",
            "description": "Figure 4, reload depleted SR to endogenous content", "unit": "s",
            "model_value": seconds, "reported_value": mean, "reported_se": spec["reload_sem_s"],
            "ci_min": mean - margin, "ci_max": mean + margin,
            "passed": mean - margin <= seconds <= mean + margin,
        })
    return records
