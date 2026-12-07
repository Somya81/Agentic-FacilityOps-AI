
import pandas as pd

# Load hybrid anomaly results
df = pd.read_csv("data/hybrid_anomaly_results.csv")

# Convert timestamp into datetime format
df["timestamp"] = pd.to_datetime(df["timestamp"])

# Extract hour from timestamp
df["hour"] = df["timestamp"].dt.hour

# Select only detected anomaly records
anomalies = df[df["hybrid_anomaly"] == True].copy()

# Display label for simulated dataset evaluation only
anomalies["alert_type"] = anomalies["ground_truth_anomaly"].apply(
    lambda x: "Known Simulated Anomaly" if x == 1
    else "Needs Investigation"
)

print("Total Detected Anomalies:", len(anomalies))

print("\nDetected Anomaly Records:")
print(
    anomalies[
        ["timestamp", "building_id", "ground_truth_anomaly", "anomaly_reason"]
    ].to_string(index=False)
)


# Generate recommendations using sensor readings
def generate_recommendation(row):

    # Check unusual overnight electricity consumption
    if (
        row["hour"] <= 5
        and row["occupancy"] <= 5
        and row["electricity_kwh"] > 15
    ):
        return "Check whether unnecessary electrical equipment is running overnight."

    # Check high water usage during low occupancy
    elif (
        row["occupancy"] <= 5
        and row["water_liter"] > 25
    ):
        return "Inspect water pipelines and fixtures for possible leakage."

    # Check high lighting consumption during low occupancy
    elif (
        row["occupancy"] <= 5
        and row["lighting_consumption_kwh"] > 2
    ):
        return "Review lighting schedules and switch off unused lights."

    # Check unusually high HVAC consumption
    elif row["hvac_consumption_kwh"] > 30:
        return "Check HVAC settings, cooling efficiency and operating schedules."

    else:
        return "Investigate the unusual sensor readings in this building."


# Generate recommendations for all detected anomalies
anomalies["recommendation"] = anomalies.apply(
    generate_recommendation,
    axis=1
)


# Display energy saving recommendations
print("\nEnergy Saving Recommendations:")
print(
    anomalies[
        [
            "timestamp",
            "building_id",
            "alert_type",
            "occupancy",
            "electricity_kwh",
            "water_liter",
            "hvac_consumption_kwh",
            "lighting_consumption_kwh",
            "recommendation"
        ]
    ].to_string(index=False)
)


# Save energy recommendations
anomalies.to_csv(
    "data/energy_recommendations.csv",
    index=False
)

print("\nEnergy Recommendations Saved Successfully!")
