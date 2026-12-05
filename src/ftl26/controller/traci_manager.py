"""Decoupled TraCI socket and traffic light phase duration interface."""

import os
import sys
from pathlib import Path
from typing import Iterable, Optional


def ensure_sumo_tools_on_path() -> Path:
    """Verify SUMO_HOME is configured and add SUMO_HOME/tools to sys.path."""
    sumo_home = os.environ.get("SUMO_HOME")
    if not sumo_home:
        raise EnvironmentError("SUMO_HOME environment variable is not set.")
    tools_path = Path(sumo_home) / "tools"
    if not tools_path.exists():
        raise FileNotFoundError(f"SUMO tools directory not found at: {tools_path}")
    tools_str = str(tools_path)
    if tools_str not in sys.path:
        sys.path.append(tools_str)
    return tools_path


class TraCIManager:
    """Manages TraCI lifecycle, detector reads, and signal phase updates."""

    def __init__(
        self,
        tls_id: str = "clusterJ5_J7_J8",
        arrival_edge: str = "edge_L1_in",
        queue_edges: Optional[Iterable[str]] = None,
        use_gui: bool = False,
    ) -> None:
        ensure_sumo_tools_on_path()
        import traci  # noqa: WPS433

        self._traci = traci
        self.tls_id = tls_id
        self.arrival_edge = arrival_edge
        self.queue_edges = list(queue_edges) if queue_edges is not None else ["edge_L3_in", "edge_L4_in"]
        self.binary = "sumo-gui" if use_gui else "sumo"

    def start(self, sumocfg_path: Path) -> None:
        """Start a SUMO simulation session for the given .sumocfg file."""
        cmd = [self.binary, "-c", str(sumocfg_path), "--start", "--quit-on-end"]
        self._traci.start(cmd)

    def has_active_vehicles(self) -> bool:
        """Return True while vehicles remain expected in the simulation."""
        return self._traci.simulation.getMinExpectedNumber() > 0

    def step(self) -> None:
        """Advance simulation by one step."""
        self._traci.simulationStep()

    def get_current_phase(self) -> int:
        """Return active phase index for the managed traffic light."""
        return int(self._traci.trafficlight.getPhase(self.tls_id))

    def get_arrival_and_queue(self) -> tuple[int, int]:
        """Read current vehicle count on arrival edge and halting count on cross-street edges."""
        arrival = int(self._traci.edge.getLastStepVehicleNumber(self.arrival_edge))
        queue = sum(int(self._traci.edge.getLastStepHaltingNumber(edge)) for edge in self.queue_edges)
        return arrival, queue

    def set_phase_duration(self, duration_seconds: float) -> None:
        """Set remaining duration of the current traffic light phase."""
        self._traci.trafficlight.setPhaseDuration(self.tls_id, float(duration_seconds))

    def close(self) -> None:
        """Close the TraCI connection safely."""
        try:
            self._traci.close()
        except Exception:
            pass

