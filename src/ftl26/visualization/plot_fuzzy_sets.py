"""Generate 300 DPI membership function plots and 3D Mamdani control surface."""

from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import skfuzzy as fuzz

from ftl26.config import get_project_root, load_yaml_config
from ftl26.controller.fuzzy_engine import MamdaniTrafficController


def plot_membership_functions(output_path: Path) -> None:
    """Plot 3-panel triangular membership functions for arrival, queue, and green_duration."""
    cfg = load_yaml_config("configs/fuzzy_params.yaml")
    variables = cfg["variables"]

    fig, axes = plt.subplots(1, 3, figsize=(16, 4.8))
    specs = [
        ("arrival", "Arrival (vehicles on edge_L1_in)", "Vehicles", axes[0]),
        ("queue", "Queue (halting vehicles on L3/L4)", "Vehicles", axes[1]),
        ("green_duration", "Green Duration (output)", "Duration (s)", axes[2]),
    ]
    colors = ["#2563eb", "#16a34a", "#dc2626"]

    for var_key, title, xlabel, ax in specs:
        var_cfg = variables[var_key]
        x = np.arange(var_cfg["min"], var_cfg["max"] + var_cfg["step"], var_cfg["step"])
        for (term, mf), color in zip(var_cfg["membership_functions"].items(), colors):
            y = fuzz.trimf(x, mf["vertices"])
            ax.plot(x, y, linewidth=2.2, color=color, label=f"{term} ({mf['label']})")
            ax.fill_between(x, 0, y, color=color, alpha=0.08)

        ax.set_title(title, fontsize=11, fontweight="bold")
        ax.set_xlabel(xlabel, fontsize=10)
        ax.set_ylabel("Membership Degree", fontsize=10)
        ax.set_ylim(-0.05, 1.08)
        ax.grid(True, linestyle="--", alpha=0.5)
        ax.legend(loc="best", fontsize=8.5)

    fig.suptitle("[FTL26] Mamdani Fuzzy Inference Membership Functions", fontsize=13, fontweight="bold", y=1.02)
    plt.tight_layout()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved membership functions -> {output_path}")


def plot_control_surface_3d(output_path: Path) -> None:
    """Plot 3D Mamdani control surface (arrival x queue -> green_duration) at 300 DPI."""
    controller = MamdaniTrafficController()
    arr_vals = np.linspace(0, 80, 33)
    que_vals = np.linspace(0, 45, 31)
    arr_grid, que_grid = np.meshgrid(arr_vals, que_vals)
    z_grid = np.zeros_like(arr_grid)

    for i in range(arr_grid.shape[0]):
        for j in range(arr_grid.shape[1]):
            z_grid[i, j] = controller.compute(float(arr_grid[i, j]), float(que_grid[i, j]))

    fig = plt.figure(figsize=(10, 7))
    ax = fig.add_subplot(111, projection="3d")
    surf = ax.plot_surface(arr_grid, que_grid, z_grid, cmap="viridis", edgecolor="none", alpha=0.92)

    ax.set_xlabel("Arrival (vehicles)", fontsize=10, labelpad=8)
    ax.set_ylabel("Cross-Street Queue (vehicles)", fontsize=10, labelpad=8)
    ax.set_zlabel("Green Duration (s)", fontsize=10, labelpad=8)
    ax.set_title(
        "[FTL26] Mamdani Fuzzy Control Surface (Centroid Defuzzification)",
        fontsize=12, fontweight="bold", pad=14,
    )
    ax.view_init(elev=28, azim=-130)
    fig.colorbar(surf, shrink=0.55, aspect=12, pad=0.1, label="Green Duration (s)")

    plt.tight_layout()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved 3D control surface -> {output_path}")


def main() -> None:
    root = get_project_root()
    fuzzy_dir = root / "assets" / "fuzzy_system"
    plot_membership_functions(fuzzy_dir / "membership_functions.png")
    plot_control_surface_3d(fuzzy_dir / "control_surface_3d.png")


if __name__ == "__main__":
    main()
