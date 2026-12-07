
"""Generate a grouped bar chart for device-level classification."""

import argparse
from pathlib import Path

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-id", required=True)
    args = parser.parse_args()

    # Load device-level evaluation results
    input_path = (
        Path("results/simulation_evaluation")
        / args.run_id
        / "device_summary.csv"
    )

    df = pd.read_csv(input_path)

    # Set device positions and bar width
    x = np.arange(len(df))
    width = 0.25

    fig, ax = plt.subplots(figsize=(10, 6))

    # Plot actual legitimate packets
    bars1 = ax.bar(
        x - width,
        df["legitimate_packets"],
        width,
        label="Actual Legitimate",
        color="seagreen"
    )

    # Plot actual attack packets
    bars2 = ax.bar(
        x,
        df["attack_packets"],
        width,
        label="Actual Attack",
        color="firebrick"
    )

    # Plot predicted attack packets
    bars3 = ax.bar(
        x + width,
        df["predicted_attacks"],
        width,
        label="Predicted Attack",
        color="steelblue"
    )

    # Display packet counts above each bar
    ax.bar_label(bars1, padding=3)
    ax.bar_label(bars2, padding=3)
    ax.bar_label(bars3, padding=3)

    # Configure chart
    ax.set_title("Device-Level Classification Results")
    ax.set_xlabel("IoT Device")
    ax.set_ylabel("Number of MQTT PUBLISH Packets")

    ax.set_xticks(x)
    ax.set_xticklabels(df["device_id"])

    ax.set_ylim(0, df["predicted_attacks"].max() * 1.2)

    ax.legend()
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    ax.set_axisbelow(True)

    fig.tight_layout()

    # Save high-resolution figures
    output_dir = Path("results/figures") / args.run_id
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / "device_classification.png"

    fig.savefig(output_path, dpi=300, bbox_inches="tight")

    fig.savefig(
        output_dir / "device_classification.pdf",
        bbox_inches="tight"
    )

    print(f"Figure saved to: {output_path}")

    plt.show()

if __name__ == "__main__":
    main()