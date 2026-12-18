"""Validation tests for Cossio-Bolanos et al. (2022, PeerJ, PMC8957281) DXA BMD/BMC priors."""
from pathlib import Path
from typing import Any, Dict, List
import yaml

from wob_physio.model import load_adaptation_model

HERE = Path(__file__).resolve().parent


def load_numbers() -> Dict[str, Any]:
    with open(HERE / "numbers.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def run_checks(r=None) -> List[Dict[str, Any]]:
    data = load_numbers()
    r_adapt = load_adaptation_model()
    available = set(r_adapt.getGlobalParameterIds()) | set(r_adapt.getFloatingSpeciesIds())
    assert "Bone_BMD_g_cm2" in available and "Bone_BMC_kg" in available, (
        "Model does not yet expose whole-body bone density/content states (Bone_BMD_g_cm2, Bone_BMC_kg)"
    )
    raise AssertionError("Sex- and age-conditioned Bone_BMD_g_cm2 / Bone_BMC_kg prior checks not yet wired")


def run_structural_checks(r=None) -> List[Dict[str, Any]]:
    run_checks(r=r)
    return []


def test_cossio_bolanos_2022():
    run_checks()
    run_structural_checks()
