"""Compare isometric myofibrillar ATP turnover, excluding pump and basal costs."""
from math import hypot
from pathlib import Path

import yaml

from wob_physio.model import load_global_model


def run_checks(r=None):
    data = yaml.safe_load(Path(__file__).with_name('numbers.yaml').read_text())
    protocol = data['protocol']
    model = load_global_model() if r is None else r
    model.resetAll()
    model['GlobalPower'] = 0
    model['M_legs_UseDirectDrive'] = 1
    records = []

    def record(key, value, mean, sem, unit):
        margin = 1.96 * sem
        records.append({
            'paper_id': data['paper_id'], 'doi': data['doi'], 'human_verified': data['human_verified'],
            'param_key': key, 'model_param': 'J_myosin', 'model_value': value,
            'unit': unit, 'reported_value': mean, 'reported_se': sem,
            'ci_min': mean - margin, 'ci_max': mean + margin, 'passed': abs(value - mean) <= margin,
            'description': 'Fresh isometric myofibrillar ATPase vs Table 2 estimates at 35 C',
        })

    for key in ('type_I', 'type_IIA'):
        spec = data['parameters'][key]
        pool = "Slow" if spec["alpha_slow"] else "Fast"
        prefix = f"M_legs_{pool}_"
        model[f"M_legs_u_{pool.lower()}_direct"] = 1
        model[f"[{prefix}Ca]"] = 0.1
        flux = model[prefix + "J_myosin"] * model[prefix + "water_fraction"] / 60
        record(key, flux, spec['reported_value'], spec['reported_se'], protocol['unit'])

    slow, fast = records
    ratio = fast['reported_value'] / slow['reported_value']
    ratio_sem = ratio * hypot(fast['reported_se'] / fast['reported_value'],
                              slow['reported_se'] / slow['reported_value'])
    record('fast_to_slow_atpase_ratio', fast['model_value'] / slow['model_value'],
           ratio, ratio_sem, 'dimensionless')
    return records