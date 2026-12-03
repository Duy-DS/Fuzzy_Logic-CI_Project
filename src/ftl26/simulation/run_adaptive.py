"""Adaptive Mamdani fuzzy-logic SUMO simulation runner."""

import argparse
from typing import Iterable, Optional

from ftl26.config import get_project_root, load_yaml_config
from ftl26.controller.fuzzy_engine import MamdaniTrafficController
from ftl26.controller.traci_manager import TraCIManager


def run_scenario(
    scenario_id: int,
    controller: MamdaniTrafficController,
    traci_mgr: TraCIManager,
    scenarios_dir: str,
    main_phase_idx: int = 0,
) -> None:
    """Run a single adaptive SUMO scenario via TraCI."""
    root = get_project_root()
    sumocfg_path = root / scenarios_dir / f"Scen_{scenario_id}" / f"Scen_{scenario_id}.sumocfg"
    if not sumocfg_path.exists():
        raise FileNotFoundError(f"Missing scenario config: {sumocfg_path}")

    print(f"[adaptive] Running Scenario {scenario_id}: {sumocfg_path}")
    traci_mgr.start(sumocfg_path)
    prev_phase = -1

    try:
        while traci_mgr.has_active_vehicles():
            traci_mgr.step()
            current_phase = traci_mgr.get_current_phase()

            if current_phase == main_phase_idx and current_phase != prev_phase:
                arrival_count, queue_count = traci_mgr.get_arrival_and_queue()
                green_duration = controller.compute(arrival_count, queue_count)
                traci_mgr.set_phase_duration(green_duration)

            prev_phase = current_phase
    finally:
        traci_mgr.close()

    print(f"[adaptive] Completed Scenario {scenario_id}.")


def run_all_scenarios(use_gui: Optional[bool] = None, scenario_ids: Optional[Iterable[int]] = None) -> None:
    """Run adaptive fuzzy-logic simulations across selected scenarios."""
    cfg = load_yaml_config("configs/simulation_config.yaml")
    net_cfg = cfg["network"]
    sim_cfg = cfg["simulation"]

    gui = sim_cfg["use_gui"] if use_gui is None else use_gui
    controller = MamdaniTrafficController()
    traci_mgr = TraCIManager(
        tls_id=net_cfg["tls_id"],
        arrival_edge=net_cfg["arrival_edge"],
        queue_edges=net_cfg["queue_edges"],
        use_gui=gui,
    )

    ids = list(scenario_ids) if scenario_ids is not None else [int(s["id"]) for s in cfg["scenarios"]]
    for sid in ids:
        run_scenario(
            scenario_id=sid,
            controller=controller,
            traci_mgr=traci_mgr,
            scenarios_dir=sim_cfg["scenarios_dir"]["adaptive"],
            main_phase_idx=int(net_cfg["main_green_phase_index"]),
        )


def main() -> None:
    parser = argparse.ArgumentParser(description="FTL26 Adaptive Fuzzy-Logic Simulation Runner")
    parser.add_argument("--gui", action="store_true", help="Launch sumo-gui instead of headless sumo.")
    parser.add_argument("--scenarios", nargs="+", type=int, help="Specific scenario IDs (1-9) to run.")
    args = parser.parse_args()
    run_all_scenarios(use_gui=args.gui, scenario_ids=args.scenarios)


if __name__ == "__main__":
    main()
