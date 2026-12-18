"""Validation tests for Kubo et al. (2017, Physiol Rep, PMC5555899) isometric vs. plyometric tendon."""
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
    assert "M_legs_Tendon_stiffness" in available and "M_legs_Tendon_CSA" in available, (
        "Model does not yet expose tendon stiffness/CSA states (M_legs_Tendon_stiffness, M_legs_Tendon_CSA)"
    )
    raise AssertionError("Isometric vs plyometric tendon strain-duration remodeling checks not yet wired")


def run_structural_checks(r=None) -> List[Dict[str, Any]]:
    run_checks(r=r)
    return []


def test_kubo_2017():
    run_checks()
    run_structural_checks()
