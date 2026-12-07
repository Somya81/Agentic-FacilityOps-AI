
import pandas as pd
import random
from datetime import datetime, timedelta
from pathlib import Path

random.seed(42)

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

buildings = ["B001", "B002", "B003"]
access_points = ["Main Gate", "Office Gate", "Server Room", "Lab Entrance", "Parking Gate"]
person_types = ["Employee", "Visitor"]
directions = ["Entry", "Exit"]
auth_methods = ["RFID", "Biometric", "Visitor Pass"]

records = []
start_time = datetime(2026, 10, 1)

for i in range(1000):
    timestamp = start_time + timedelta(minutes=random.randint(0, 43200))

    person_type = random.choice(person_types)
    access_point = random.choice(access_points)
    building = random.choice(buildings)
    direction = random.choice(directions)
    auth_method = random.choice(auth_methods)

    # Simulated suspicious or denied access scenarios
    if random.random() < 0.12:
        status = "Denied"
        reason = random.choice([
            "Invalid Credential",
            "Expired Visitor Pass",
            "Access Restricted"
        ])
    else:
        status = "Granted"
        reason = "Authorized Access"

    records.append({
        "timestamp": timestamp,
        "building_id": building,
        "person_id": f"P{random.randint(1000, 1200)}",
        "person_type": person_type,
        "access_point": access_point,
        "direction": direction,
        "access_status": status,
        "reason": reason,
        "authentication_method": auth_method
    })

df = pd.DataFrame(records)
df = df.sort_values("timestamp").reset_index(drop=True)

output_path = DATA_DIR / "access_logs.csv"
df.to_csv(output_path, index=False)

print("Security dataset generated successfully!")
print(f"Total records: {len(df)}")
print(f"Saved to: {output_path}")
print(df.head())
