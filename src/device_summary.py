
import argparse
from pathlib import Path

import pandas as pd

parser = argparse.ArgumentParser()
parser.add_argument("--run-id", required=True)
args = parser.parse_args()

input_path = (
    Path("results/simulation_evaluation")
    / args.run_id
    / "packet_predictions.csv"
)

df = pd.read_csv(input_path)

summary = df.groupby("device_id").agg(
    legitimate_packets=(
        "actual_state",
        lambda x: (x == "legitimate").sum()
    ),
    attack_packets=(
        "actual_state",
        lambda x: (x == "attack").sum()
    ),
    predicted_attacks=(
        "predicted_state",
        lambda x: (x == "attack").sum()
    ),
    mean_attack_probability=(
        "attack_probability", "mean"
    )
)

summary = summary.round(4)

print("\nDevice-Level Evaluation:\n")
print(summary.to_string())

output_path = input_path.parent / "device_summary.csv"
summary.to_csv(output_path)

print(f"\nTable saved to: {output_path}")
