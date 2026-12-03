"""Unit and boundary tests for the decoupled MamdaniTrafficController (no SUMO required)."""

import sys
import pytest

from ftl26.controller.fuzzy_engine import MamdaniTrafficController


@pytest.fixture(scope="module")
def controller() -> MamdaniTrafficController:
    return MamdaniTrafficController()


def test_no_traci_dependency() -> None:
    """Fuzzy engine must be testable without importing traci."""
    assert "traci" not in sys.modules


@pytest.mark.parametrize(
    ("arrival", "queue", "min_expected", "max_expected"),
    [
        (0, 0, 5.0, 15.0),      # Boundary: 0 veh/h (empty intersection -> Short)
        (10, 5, 5.0, 18.0),     # Low arrival, short queue -> Short
        (40, 22.5, 25.0, 35.0),  # Midpoint MY & M -> Medium (~30s)
        (70, 2, 40.0, 55.0),    # Peak one-way arrival, short cross-queue -> Long
        (80, 0, 40.0, 55.0),    # Boundary: max arrival, zero queue -> Long
        (75, 42, 25.0, 35.0),   # Gridlock both ways -> Medium (fairness split)
        (80, 45, 25.0, 35.0),   # Boundary: max arrival & max queue -> Medium
    ],
)
def test_mamdani_rule_regimes(
    controller: MamdaniTrafficController,
    arrival: float,
    queue: float,
    min_expected: float,
    max_expected: float,
) -> None:
    """Verify green duration falls within expected linguistic regime bounds."""
    duration = controller.compute(arrival, queue)
    assert isinstance(duration, float)
    assert min_expected <= duration <= max_expected


def test_input_clamping_for_extreme_flows(controller: MamdaniTrafficController) -> None:
    """Out-of-range inputs (e.g., negative or >4,590 veh/h burst) must clamp safely."""
    low = controller.compute(-10, -5)
    zero = controller.compute(0, 0)
    assert low == zero

    high = controller.compute(150, 90)
    max_bound = controller.compute(80, 45)
    assert high == max_bound
