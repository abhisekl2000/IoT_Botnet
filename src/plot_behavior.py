
"""Plot MQTT publishing behavior for each simulated IoT device."""

import argparse
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--compromise-time", type=float, default=30)
    parser.add_argument("--window-size", type=int, default=10)
    args = parser.parse_args()

    # Load behavioral features
    run_dir = Path("data/simulation") / args.run_id
    df = pd.read_csv(run_dir / "behavioral_features.csv")

    # Convert window timestamps to elapsed simulation time
    df["elapsed_time"] = (
        df["window_start"] - df["window_start"].min()
    )

    # Create the figure
    fig, ax = plt.subplots(figsize=(10, 5))

    colors = {
        "thermostat_01": "blue",
        "camera_01": "green",
        "sensor_01": "red"
    }

    # Plot each device separately
    for device, group in df.groupby("device_id"):
        group = group.sort_values("elapsed_time")

        # Preserve gaps caused by excluded mixed-state windows
        times = range(
            0,
            int(df["elapsed_time"].max()) + args.window_size,
            args.window_size
        )

        series = group.set_index("elapsed_time")[
            "message_count"
        ].reindex(times)

        ax.plot(
            series.index,
            series.values,
            marker="o",
            linewidth=2,
            markersize=6,
            label=device,
            color=colors.get(device)
        )

    # Mark the compromise event
    ax.axvline(
        x=args.compromise_time,
        color="black",
        linestyle="--",
        linewidth=1.5,
        label="Sensor compromise"
    )

    ax.set_title(
        "Normal vs. Compromised MQTT Publishing Behavior"
    )
    ax.set_xlabel("Elapsed Simulation Time (seconds)")
    ax.set_ylabel(
        f"MQTT PUBLISH Messages per {args.window_size}-Second Window"
    )

    ax.set_xticks(
        range(
            0,
            int(df["elapsed_time"].max()) + args.window_size,
            args.window_size
        )
    )

    ax.set_ylim(bottom=0)
    ax.legend()
    ax.grid(True, linestyle="--", alpha=0.4)

    fig.tight_layout()

    # Save high-resolution figures for the report
    output_dir = Path("results/figures") / args.run_id
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / "publishing_frequency.png"

    fig.savefig(output_path, dpi=300, bbox_inches="tight")
    fig.savefig(
        output_dir / "publishing_frequency.pdf",
        bbox_inches="tight"
    )

    print(f"Figure saved to: {output_path}")

    plt.show()

if __name__ == "__main__":
    main()