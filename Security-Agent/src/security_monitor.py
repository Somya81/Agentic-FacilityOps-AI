
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

df = pd.read_csv(DATA_DIR / "access_logs.csv")

# Identify denied access attempts
df["security_flag"] = df["access_status"].apply(
    lambda x: "Suspicious" if x == "Denied" else "Normal"
)

# Detect repeated denied attempts by the same person
denied_counts = df[df["access_status"] == "Denied"].groupby("person_id").size()

repeated_ids = denied_counts[denied_counts >= 3].index

df.loc[df["person_id"].isin(repeated_ids), "security_flag"] = "High Alert"

# Generate security alerts
alerts = df[df["security_flag"] != "Normal"].copy()

alerts["alert_type"] = alerts["security_flag"].map({
    "Suspicious": "Denied Access",
    "High Alert": "Repeated Denied Access"
})

# Save processed data
monitor_path = DATA_DIR / "processed"
monitor_path.mkdir(parents=True, exist_ok=True)

df.to_csv(monitor_path / "access_monitoring.csv", index=False)
alerts.to_csv(monitor_path / "security_alerts.csv", index=False)

print("Security monitoring completed!")
print(f"Total access records: {len(df)}")
print(f"Denied attempts: {(df['access_status'] == 'Denied').sum()}")
print(f"Repeated suspicious persons: {len(repeated_ids)}")
print(f"Security alerts generated: {len(alerts)}")
print("\nAlert summary:")
print(alerts["alert_type"].value_counts())
