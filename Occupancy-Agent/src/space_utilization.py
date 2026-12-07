
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "processed" / "occupancy_monitoring.csv"
OUTPUT_DIR = BASE_DIR / "data" / "processed"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(INPUT_FILE)

# Calculate average room utilization
utilization = df.groupby(
    ["building_id", "floor_id", "room_id", "room_type", "capacity"]
)["occupancy_percentage"].mean().reset_index()

utilization.rename(
    columns={"occupancy_percentage": "average_utilization"},
    inplace=True
)

# Classify space utilization
def classify_utilization(value):
    if value >= 80:
        return "Highly Utilized"
    elif value >= 40:
        return "Moderately Utilized"
    else:
        return "Underutilized"

utilization["utilization_status"] = (
    utilization["average_utilization"].apply(classify_utilization)
)

# Save report
output_file = OUTPUT_DIR / "space_utilization_report.csv"
utilization.to_csv(output_file, index=False)

print("Space Utilization Analysis Completed!")
print("\nUtilization Summary:")
print(utilization["utilization_status"].value_counts())

print("\nTotal Rooms:", len(utilization))
print("\nTop 5 Utilized Rooms:")
print(
    utilization.sort_values(
        "average_utilization", ascending=False
    ).head()
)

print("\nSaved at:", output_file)
