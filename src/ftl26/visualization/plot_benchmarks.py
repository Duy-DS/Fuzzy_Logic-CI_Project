"""Generate 300 DPI throughput and waiting-time benchmark comparison charts."""

from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from ftl26.config import get_project_root, load_yaml_config


def plot_benchmarks(metrics_csv: Path, output_dir: Path) -> None:
    """Plot side-by-side bar charts comparing Static 60s vs Adaptive Fuzzy Logic."""
    df = pd.read_csv(metrics_csv)
    scenarios = [f"Scen {sid}\n({flow} veh/h)" for sid, flow in zip(df["scenario_id"], df["flow_L1_veh_per_hour"])]
    x = np.arange(len(scenarios))
    width = 0.36

    output_dir.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({"font.size": 10, "font.family": "sans-serif"})

    # 1. Throughput comparison
    fig1, ax1 = plt.subplots(figsize=(12, 6))
    r1 = ax1.bar(
        x - width / 2, df["static_throughput"], width,
        label="Static Cycle (60s)", color="#e74c3c", edgecolor="black", linewidth=0.7,
    )
    r2 = ax1.bar(
        x + width / 2, df["adaptive_throughput"], width,
        label="Mamdani Fuzzy Logic", color="#2ecc71", edgecolor="black", linewidth=0.7,
    )
    ax1.set_ylabel("Cleared Vehicles (Throughput)", fontsize=11)
    ax1.set_title(
        "[FTL26] Intersection Throughput: Static 60s vs. Mamdani Fuzzy Logic",
        fontsize=13, fontweight="bold", pad=14,
    )
    ax1.set_xticks(x)
    ax1.set_xticklabels(scenarios, fontsize=9)
    ax1.legend(loc="upper left")
    ax1.grid(axis="y", linestyle="--", alpha=0.6)
    ax1.bar_label(r1, padding=3, fontsize=8.5)
    ax1.bar_label(r2, padding=3, fontsize=8.5)
    plt.tight_layout()
    tp_path = output_dir / "throughput_comparison.png"
    plt.savefig(tp_path, dpi=300)
    plt.close(fig1)
    print(f"Saved throughput chart -> {tp_path}")

    # 2. Average waiting time comparison
    fig2, ax2 = plt.subplots(figsize=(12, 6))
    w1 = ax2.bar(
        x - width / 2, df["static_avg_wait_s"], width,
        label="Static Cycle (60s)", color="#e74c3c", edgecolor="black", linewidth=0.7,
    )
    w2 = ax2.bar(
        x + width / 2, df["adaptive_avg_wait_s"], width,
        label="Mamdani Fuzzy Logic", color="#3498db", edgecolor="black", linewidth=0.7,
    )
    ax2.set_ylabel("Average Waiting Time (s/vehicle)", fontsize=11)
    ax2.set_title(
        "[FTL26] Average Waiting Time: Static 60s vs. Mamdani Fuzzy Logic",
        fontsize=13, fontweight="bold", pad=14,
    )
    ax2.set_xticks(x)
    ax2.set_xticklabels(scenarios, fontsize=9)
    ax2.legend(loc="upper left")
    ax2.grid(axis="y", linestyle="--", alpha=0.6)
    ax2.bar_label(w1, padding=3, fontsize=8.5, fmt="%.2f")
    ax2.bar_label(w2, padding=3, fontsize=8.5, fmt="%.2f")
    plt.tight_layout()
    wt_path = output_dir / "waiting_time_comparison.png"
    plt.savefig(wt_path, dpi=300)
    plt.close(fig2)
    print(f"Saved waiting time chart -> {wt_path}")


def main() -> None:
    cfg = load_yaml_config("configs/simulation_config.yaml")
    root = get_project_root()
    metrics_csv = root / cfg["simulation"]["metrics_summary_csv"]
    output_dir = root / "assets" / "benchmarks"
    plot_benchmarks(metrics_csv, output_dir)


if __name__ == "__main__":
    main()
