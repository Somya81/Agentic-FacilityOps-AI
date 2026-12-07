
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "processed" / "occupancy_monitoring.csv"
OUTPUT_DIR = BASE_DIR / "data" / "processed"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(INPUT_FILE)

# Identify overcrowded rooms
overcrowded = df[df["occupancy_percentage"] > 100].copy()

# Generate alert messages
overcrowded["alert"] = overcrowded.apply(
    lambda row: (
        f"Overcrowding detected in {row['room_id']}: "
        f"{row['occupancy_count']} people / {row['capacity']} capacity"
    ),
    axis=1
)

# Save alerts
output_file = OUTPUT_DIR / "overcrowding_alerts.csv"
overcrowded.to_csv(output_file, index=False)

print("Overcrowding Detection Completed!")
print("Total Overcrowding Alerts:", len(overcrowded))

print("\nAlert Preview:")
print(overcrowded[
    ["timestamp", "building_id", "room_id",
     "occupancy_count", "capacity", "alert"]
].head())

print("\nSaved at:", output_file)
