"""Integration smoke test for SUMO_HOME and TraCI availability (converted from test_traci.ipynb)."""

import os
from pathlib import Path
import pytest

from ftl26.controller.traci_manager import ensure_sumo_tools_on_path


def test_sumo_home_and_traci_import() -> None:
    """Verify SUMO_HOME is configured and traci can be imported when SUMO is installed."""
    sumo_home = os.environ.get("SUMO_HOME")
    if not sumo_home:
        pytest.skip("SUMO_HOME not set in environment (skipping TraCI integration check).")

    tools_path = ensure_sumo_tools_on_path()
    assert Path(tools_path).exists()

    import traci  # noqa: WPS433

    assert hasattr(traci, "start")
    assert hasattr(traci, "trafficlight")

