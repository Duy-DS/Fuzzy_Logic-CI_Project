"""Unified CLI scenario generator for adaptive and baseline_static SUMO experiments."""

import argparse
from pathlib import Path
from typing import Dict, List

from ftl26.config import get_project_root, load_yaml_config


def build_route_xml(scenario_id: int, flow_l1: int, fixed_demand: Dict[str, int]) -> str:
    """Build SUMO route XML content for a single scenario."""
    flow_l1_line = (
        ""
        if flow_l1 == 0
        else (
            f'    <flow id="flow_L1_KB{scenario_id}" type="mixed_traffic" '
            f'begin="0" end="3600" vehsPerHour="{flow_l1}" '
            f'route="route_dist_L1" departLane="best"/>'
        )
    )

    return f"""<routes>
    <vType id="car_standard" accel="0.8" decel="4.5" sigma="0.5" length="5" maxSpeed="70"/>

    <vTypeDistribution id="mixed_traffic">
        <vType id="car" vClass="passenger" length="5" accel="0.8" decel="4.5"
               maxSpeed="20" probability="0.70"/>
        <vType id="moto" vClass="motorcycle" length="2" accel="1.2" decel="6.0"
               maxSpeed="20" probability="0.20"/>
        <vType id="bus" vClass="bus" length="12" accel="0.4" decel="3.0"
               maxSpeed="15" probability="0.10"/>
    </vTypeDistribution>

    <routeDistribution id="route_dist_L1">
        <route id="L1_straight" edges="edge_L1_in edge_L1_out" probability="0.70"/>
        <route id="L1_right" edges="edge_L1_in edge_L3_out" probability="0.15"/>
        <route id="L1_left" edges="edge_L1_in edge_L4_out" probability="0.15"/>
    </routeDistribution>

{flow_l1_line}
    <flow id="flow_L2" type="mixed_traffic" begin="0" end="3600"
          vehsPerHour="{fixed_demand['flow_L2_veh_per_hour']}"
          from="edge_L2_in" to="edge_L2_out" departLane="best"/>
    <flow id="flow_L3" type="mixed_traffic" begin="0" end="3600"
          vehsPerHour="{fixed_demand['flow_L3_veh_per_hour']}"
          from="edge_L3_in" to="edge_L3_out" departLane="best"/>
    <flow id="flow_L4" type="mixed_traffic" begin="0" end="3600"
          vehsPerHour="{fixed_demand['flow_L4_veh_per_hour']}"
          from="edge_L4_in" to="edge_L4_out" departLane="best"/>

    <personFlow id="pedestrian_cross_1" begin="0" end="3600"
                personsPerHour="{fixed_demand['pedestrian_cross_1_per_hour']}">
        <walk from="edge_L1_in" to="edge_L2_out"/>
    </personFlow>

    <personFlow id="pedestrian_cross_2" begin="0" end="3600"
                personsPerHour="{fixed_demand['pedestrian_cross_2_per_hour']}">
        <walk from="edge_L3_in" to="edge_L4_out"/>
    </personFlow>
</routes>
"""


def build_sumocfg_xml(scenario_id: int, mode: str, begin: int, end: int) -> str:
    """Build SUMO configuration XML with relative paths synchronized to the new repo layout."""
    log_subdir = "adaptive" if mode == "adaptive" else "baseline_static"
    return f"""<configuration>
    <input>
        <net-file value="../../../../sumo_networks/cross.net.xml"/>
        <route-files value="Scen_{scenario_id}.rou.xml"/>
        <additional-files value="../../../../sumo_networks/addition.add.xml"/>
    </input>
    <time>
        <begin value="{begin}"/>
        <end value="{end}"/>
    </time>
    <output>
        <tripinfo-output value="../../../../results/logs/{log_subdir}/tripinfo_Scen{scenario_id}.xml"/>
        <queue-output value="../../../../results/logs/{log_subdir}/queue_Scen{scenario_id}.xml"/>
    </output>
</configuration>
"""


def generate_scenarios(mode: str) -> List[Path]:
    """Generate all 9 scenario .rou.xml and .sumocfg files for the given mode."""
    cfg = load_yaml_config("configs/simulation_config.yaml")
    root = get_project_root()

    modes = ["adaptive", "static"] if mode == "all" else [mode]
    created_files: List[Path] = []

    for m in modes:
        scenarios_dir = root / cfg["simulation"]["scenarios_dir"][m]
        logs_dir = root / cfg["simulation"]["results_logs_dir"][m]
        logs_dir.mkdir(parents=True, exist_ok=True)

        for scen in cfg["scenarios"]:
            sid = int(scen["id"])
            flow_l1 = int(scen["flow_L1"])
            scen_dir = scenarios_dir / f"Scen_{sid}"
            scen_dir.mkdir(parents=True, exist_ok=True)

            rou_path = scen_dir / f"Scen_{sid}.rou.xml"
            cfg_path = scen_dir / f"Scen_{sid}.sumocfg"

            rou_path.write_text(build_route_xml(sid, flow_l1, cfg["fixed_demand"]), encoding="utf-8")
            cfg_path.write_text(
                build_sumocfg_xml(sid, m, cfg["simulation"]["begin"], cfg["simulation"]["end"]),
                encoding="utf-8",
            )
            created_files.extend([rou_path, cfg_path])
            print(f"[{m}] Generated Scen_{sid} (L1={flow_l1} veh/h) -> {scen_dir}")

    return created_files


def main() -> None:
    parser = argparse.ArgumentParser(description="FTL26 SUMO Scenario Generator")
    parser.add_argument(
        "--mode",
        choices=["adaptive", "static", "all"],
        default="all",
        help="Target control mode to generate scenarios for.",
    )
    args = parser.parse_args()
    generate_scenarios(args.mode)


if __name__ == "__main__":
    main()
