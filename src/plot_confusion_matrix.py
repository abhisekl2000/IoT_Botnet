
"""Generate a confusion matrix for the simulation evaluation."""

import argparse
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-id", required=True)
    args = parser.parse_args()

    # Load existing predictions
    input_path = (
        Path("results/simulation_evaluation")
        / args.run_id
        / "packet_predictions.csv"
    )

    df = pd.read_csv(input_path)

    # Actual and predicted classifications
    y_true = df["actual_state"]
    y_pred = df["predicted_state"]

    # Generate confusion matrix
    cm = confusion_matrix(
        y_true,
        y_pred,
        labels=["legitimate", "attack"]
    )

    # Plot confusion matrix
    fig, ax = plt.subplots(figsize=(6, 5))

    display = ConfusionMatrixDisplay(
        confusion_matrix=cm,
        display_labels=["Legitimate", "Attack"]
    )

    display.plot(
        ax=ax,
        cmap="Blues",
        values_format="d",
        colorbar=False
    )

    ax.set_title("Random Forest - Independent Simulation Evaluation")
    ax.set_xlabel("Predicted Classification")
    ax.set_ylabel("Actual Classification")

    fig.tight_layout()

    # Save figure
    output_dir = Path("results/figures") / args.run_id
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / "confusion_matrix.png"

    fig.savefig(output_path, dpi=300, bbox_inches="tight")

    print(f"Figure saved to: {output_path}")

    plt.show()

if __name__ == "__main__":
    main()