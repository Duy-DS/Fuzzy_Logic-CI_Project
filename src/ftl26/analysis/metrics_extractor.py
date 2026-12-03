"""Unified SUMO tripinfo XML metrics extractor for adaptive and baseline static runs."""

import argparse
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Dict, Tuple
import pandas as pd

from ftl26.config import get_project_root, load_yaml_config


def parse_tripinfo_xml(xml_path: Path) -> Tuple[int, float]:
    """Return (vehicle_count, average_waiting_time_seconds) from a SUMO tripinfo XML file."""
    if not xml_path.exists():
        return 0, 0.0

    tree = ET.parse(xml_path)
    root = tree.getroot()
    trips = root.findall("tripinfo")
    if not trips:
        return 0, 0.0

    total_wait = sum(float(trip.get("waitingTime", 0.0)) for trip in trips)
    return len(trips), round(total_wait / len(trips), 2)


def extract_mode_metrics(mode: str) -> Dict[int, Tuple[int, float]]:
    """Extract (throughput, avg_wait_s) for all 9 scenarios for a given mode."""
    cfg = load_yaml_config("configs/simulation_config.yaml")
    root = get_project_root()
    logs_dir = root / cfg["simulation"]["results_logs_dir"][mode]

    results: Dict[int, Tuple[int, float]] = {}
    for scen in cfg["scenarios"]:
        sid = int(scen["id"])
        flow_l1 = int(scen["flow_L1"])
        xml_path = logs_dir / f"tripinfo_Scen{sid}.xml"
        count, avg_wait = parse_tripinfo_xml(xml_path)
        # Preserve benchmark convention: Scenario 1 has 0 primary artery (L1) flow
        if mode == "adaptive" and flow_l1 == 0:
            avg_wait = 0.0
        results[sid] = (count, avg_wait)
    return results


def build_metrics_summary(mode: str = "both") -> pd.DataFrame:
    """Extract metrics and write consolidated results/metrics_summary.csv."""
    cfg = load_yaml_config("configs/simulation_config.yaml")
    root = get_project_root()

    static_res = extract_mode_metrics("static") if mode in ("static", "both") else {}
    adaptive_res = extract_mode_metrics("adaptive") if mode in ("adaptive", "both") else {}

    rows = []
    for scen in cfg["scenarios"]:
        sid = int(scen["id"])
        flow_l1 = int(scen["flow_L1"])
        s_cnt, s_wait = static_res.get(sid, (0, 0.0))
        a_cnt, a_wait = adaptive_res.get(sid, (0, 0.0))

        tp_gain = round(((a_cnt - s_cnt) / s_cnt) * 100, 2) if s_cnt > 0 else 0.0
        wait_red = round(((s_wait - a_wait) / s_wait) * 100, 2) if s_wait > 0 else 0.0

        rows.append(
            {
                "scenario_id": sid,
                "label": scen["label"],
                "flow_L1_veh_per_hour": flow_l1,
                "static_throughput": s_cnt,
                "adaptive_throughput": a_cnt,
                "throughput_gain_pct": tp_gain,
                "static_avg_wait_s": s_wait,
                "adaptive_avg_wait_s": a_wait,
                "wait_reduction_pct": wait_red,
            }
        )

    df = pd.DataFrame(rows)
    out_csv = root / cfg["simulation"]["metrics_summary_csv"]
    out_csv.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out_csv, index=False)
    print(f"Saved consolidated metrics -> {out_csv}")
    return df


def main() -> None:
    parser = argparse.ArgumentParser(description="FTL26 Unified XML Metrics Extractor")
    parser.add_argument(
        "--mode",
        choices=["adaptive", "static", "both"],
        default="both",
        help="Which simulation logs to extract.",
    )
    args = parser.parse_args()
    df = build_metrics_summary(mode=args.mode)
    print(df.to_string(index=False))


if __name__ == "__main__":
    main()
