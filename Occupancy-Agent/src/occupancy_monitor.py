
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "raw" / "occupancy_dataset.csv"
OUTPUT_DIR = BASE_DIR / "data" / "processed"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(INPUT_FILE)

# Calculate occupancy percentage
df["occupancy_percentage"] = (
    df["occupancy_count"] / df["capacity"]
) * 100

# Classify occupancy status
def classify_occupancy(percentage):
    if percentage > 100:
        return "Overcrowded"
    elif percentage >= 80:
        return "High"
    elif percentage >= 40:
        return "Normal"
    else:
        return "Low"

df["occupancy_status"] = df["occupancy_percentage"].apply(
    classify_occupancy
)

# Save monitored occupancy data
output_file = OUTPUT_DIR / "occupancy_monitoring.csv"
df.to_csv(output_file, index=False)

print("Occupancy Monitoring Completed!")
print("\nOccupancy Status Summary:")
print(df["occupancy_status"].value_counts())

print("\nTotal Records:", len(df))
print("Overcrowded Records:",
      (df["occupancy_status"] == "Overcrowded").sum())

print("\nSaved at:", output_file)
