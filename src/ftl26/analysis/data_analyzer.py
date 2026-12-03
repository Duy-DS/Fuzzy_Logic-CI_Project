"""Single-scenario tripinfo and queue XML analyzer."""

from pathlib import Path
from typing import Tuple
import xml.etree.ElementTree as ET
import matplotlib.pyplot as plt


def analyze_waiting_time(tripinfo_file: Path) -> Tuple[int, float]:
    """Compute vehicle count and average waiting time from a SUMO tripinfo XML file."""
    tree = ET.parse(tripinfo_file)
    root = tree.getroot()
    trips = root.findall("tripinfo")
    total_waiting_time = sum(float(trip.get("waitingTime", 0.0)) for trip in trips)
    count = len(trips)
    avg_wait = total_waiting_time / count if count > 0 else 0.0
    print(f"File: {tripinfo_file} | Vehicles: {count} | Avg Wait: {avg_wait:.2f}s")
    return count, avg_wait


def plot_queue_length(
    queue_file: Path,
    lane_id: str = "E5_0",
    output_path: Path = Path("assets/benchmarks/queue_chart.png"),
) -> None:
    """Plot queue length (vehicles) over simulation time for a target lane."""
    tree = ET.parse(queue_file)
    root = tree.getroot()

    times = []
    queues = []
    for data in root.findall("data"):
        timestep = float(data.get("timestep", 0.0))
        for lanes in data.findall("lanes"):
            for lane in lanes.findall("lane"):
                if lane.get("id") == lane_id:
                    times.append(timestep)
                    queue_len_m = float(lane.get("queueing_length", 0.0))
                    queues.append(int(queue_len_m / 7.5))

    output_path.parent.mkdir(parents=True, exist_ok=True)
    plt.figure(figsize=(10, 5))
    plt.plot(times, queues, label=f"Queue ({lane_id})", color="#2563eb", linewidth=2)
    plt.xlabel("Simulation Time (s)", fontsize=11)
    plt.ylabel("Queued Vehicles", fontsize=11)
    plt.title(f"Queue Length Over Time - Lane {lane_id}", fontsize=13, fontweight="bold")
    plt.legend()
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.tight_layout()
    plt.savefig(output_path, dpi=300)
    plt.close()
    print(f"Saved queue chart -> {output_path}")
