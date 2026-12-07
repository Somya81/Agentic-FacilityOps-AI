
import pandas as pd
import numpy as np
from pathlib import Path

np.random.seed(42)

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "data" / "raw"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Facility details
buildings = ["B001", "B002", "B003"]
floors = ["Floor_1", "Floor_2", "Floor_3"]
rooms = ["Conference_Room", "Meeting_Room", "Open_Office",
         "Training_Room", "Cafeteria"]

capacities = {
    "Conference_Room": 20,
    "Meeting_Room": 10,
    "Open_Office": 50,
    "Training_Room": 30,
    "Cafeteria": 40
}

records = []

timestamps = pd.date_range(
    start="2026-10-01",
    periods=30 * 24,
    freq="h"
)

for building in buildings:
    for floor in floors:
        for room in rooms:

            capacity = capacities[room]

            for timestamp in timestamps:

                hour = timestamp.hour
                weekday = timestamp.weekday()

                # Simulate occupancy patterns
                if weekday >= 5 or hour < 8 or hour >= 19:
                    occupancy = np.random.randint(0, max(2, capacity // 10))
                elif 9 <= hour <= 17:
                    occupancy = np.random.randint(
                        int(capacity * 0.2),
                        capacity + 1
                    )
                else:
                    occupancy = np.random.randint(
                        0, int(capacity * 0.4) + 1
                    )

                # Add occasional overcrowding
                if np.random.random() < 0.01:
                    occupancy = int(capacity * np.random.uniform(1.05, 1.25))

                occupancy_percentage = round(
                    (occupancy / capacity) * 100, 2
                )

                records.append({
                    "timestamp": timestamp,
                    "building_id": building,
                    "floor_id": floor,
                    "room_id": f"{building}_{floor}_{room}",
                    "room_type": room,
                    "capacity": capacity,
                    "occupancy_count": occupancy,
                    "occupancy_percentage": occupancy_percentage
                })

df = pd.DataFrame(records)

output_file = OUTPUT_DIR / "occupancy_dataset.csv"
df.to_csv(output_file, index=False)

print("Occupancy Dataset Generated Successfully!")
print("Total Records:", len(df))
print("Total Buildings:", df["building_id"].nunique())
print("Total Rooms:", df["room_id"].nunique())
print("Columns:", list(df.columns))
print("\nDataset Preview:")
print(df.head())
print("\nSaved at:", output_file)
