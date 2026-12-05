"""Static 60s fixed-cycle SUMO baseline simulation runner."""

import argparse
import subprocess
from typing import Iterable, Optional

from ftl26.config import get_project_root, load_yaml_config


def run_batch_static_simulation(scenario_ids: Optional[Iterable[int]] = None) -> None:
    """Execute headless SUMO simulations for baseline static-cycle scenarios."""
    cfg = load_yaml_config("configs/simulation_config.yaml")
    root = get_project_root()

    scenarios_dir = root / cfg["simulation"]["scenarios_dir"]["static"]
    logs_dir = root / cfg["simulation"]["results_logs_dir"]["static"]
    logs_dir.mkdir(parents=True, exist_ok=True)

    ids = list(scenario_ids) if scenario_ids is not None else [int(s["id"]) for s in cfg["scenarios"]]
    for sid in ids:
        sumocfg = scenarios_dir / f"Scen_{sid}" / f"Scen_{sid}.sumocfg"
        tripinfo_out = logs_dir / f"tripinfo_Scen{sid}.xml"

        if not sumocfg.exists():
            print(f"[static] Warning: missing config {sumocfg}")
            continue

        cmd = [
            "sumo",
            "-c",
            str(sumocfg),
            "--tripinfo-output",
            str(tripinfo_out),
            "--quit-on-end",
            "true",
        ]
        print(f"[static] Running Scenario {sid}...")
        subprocess.run(cmd, check=True)
        print(f"[static] Saved tripinfo -> {tripinfo_out}")


def main() -> None:
    parser = argparse.ArgumentParser(description="FTL26 Baseline Static Simulation Runner")
    parser.add_argument("--scenarios", nargs="+", type=int, help="Specific scenario IDs (1-9) to run.")
    args = parser.parse_args()
    run_batch_static_simulation(scenario_ids=args.scenarios)


if __name__ == "__main__":
    main()
