import pandas as pd
import numpy as np
df = pd.read_csv("data/facility_energy_dataset.csv")
df["timestamp"] = pd.to_datetime(df["timestamp"])

df["hour"] = df["timestamp"].dt.hour

print(df.head())

features = [
    "electricity_kwh",
    "hvac_consumption_kwh",
    "lighting_consumption_kwh",
    "water_liter",
    "occupancy",
    "temperature_c",
    "hour"
]


X = df[features]

from sklearn.ensemble import IsolationForest
model = IsolationForest(
    contamination=0.003,
    random_state=42
)
model.fit(X)
predictions = model.predict(X)
print(predictions)

anomaly_count = np.sum(predictions == -1)

print("Total anomalies detected:", anomaly_count)
df["predicted_anomaly"] = predictions

print(df[df["predicted_anomaly"] == -1][
    ["timestamp", "building_id", "electricity_kwh",
     "hvac_consumption_kwh", "ground_truth_anomaly"]
])

from sklearn.metrics import confusion_matrix, classification_report

# Precision	Model ne jitni anomalies batayi, unmein kitni actually anomalies thi?
# Recall	Total actual anomalies mein se kitni model ne pakdi?
# F1-score	Precision aur Recall ka balanced score
# Support	Dataset mein actual records ki count

y_true = df["ground_truth_anomaly"]

y_pred = (predictions == -1).astype(int)

print("\nConfusion Matrix:")
print(confusion_matrix(y_true, y_pred))

print("\nClassification Report:")
print(classification_report(y_true, y_pred))



missed_anomalies = df[
    (df["ground_truth_anomaly"] == 1) &
    (df["predicted_anomaly"] == 1)
]

print("\nMissed Anomalies:")
print(missed_anomalies[
    ["timestamp", "building_id", "occupancy",
     "temperature_c", "electricity_kwh",
     "water_liter", "hvac_consumption_kwh",
     "lighting_consumption_kwh", "anomaly_reason"]
].to_string(index=False))



# Night-time water consumption baseline

night_data = df[
    (df["hour"] >= 0) &
    (df["hour"] <= 5)
]

night_water_baseline = night_data.groupby("building_id")[
    "water_liter"
].mean()

print("\nNight-time Average Water Consumption:")
print(night_water_baseline)


# Context-based water anomaly detection

df["night_water_baseline"] = df["building_id"].map(
    night_water_baseline
)

df["water_anomaly"] = (
    (df["hour"] <= 5) &
    (df["water_liter"] > 3 * df["night_water_baseline"])
)

print("\nWater Anomalies Detected:")

print(df[df["water_anomaly"] == True][
    ["timestamp", "building_id", "water_liter",
     "night_water_baseline"]
].to_string(index=False))


# Night-time electricity consumption baseline

night_electricity_baseline = night_data.groupby("building_id")[
    "electricity_kwh"
].mean()

print("\nNight-time Average Electricity Consumption:")
print(night_electricity_baseline)


# Context-based overnight electricity detection

df["night_electricity_baseline"] = df["building_id"].map(
    night_electricity_baseline
)

df["electricity_anomaly"] = (
    (df["hour"] <= 5) &
    (df["occupancy"] <= 2) &
    (df["electricity_kwh"] > 1.5 * df["night_electricity_baseline"])
)

print("\nOvernight Electricity Anomalies:")

print(df[df["electricity_anomaly"] == True][
    ["timestamp", "building_id", "occupancy",
     "electricity_kwh", "night_electricity_baseline"]
].to_string(index=False))


# B002: Normal 3 AM electricity consumption

b002_3am = df[
    (df["building_id"] == "B002") &
    (df["hour"] == 3) 
  
]

print("\nB002 Normal 3 AM Readings:")

print(b002_3am[
    ["timestamp", "occupancy", "electricity_kwh"]
].head(10).to_string(index=False))


# B002 normal 3 AM consumption statistics

print("\nB002 Normal 3 AM Statistics:")

print("Average:")
print(b002_3am["electricity_kwh"].mean())

print("\nMaximum:")
print(b002_3am["electricity_kwh"].max())

print("\nStandard Deviation:")
print(b002_3am["electricity_kwh"].std())

# Actual missed anomaly at 3 AM

print("\nActual 3 AM Anomaly:")

print(df[
    (df["building_id"] == "B002") &
    (df["timestamp"] == "2026-10-17 03:00:00")
][
    ["timestamp", "occupancy", "electricity_kwh"]
].to_string(index=False))


# B002: 3 AM contextual anomaly check

b002_3am_mean = b002_3am["electricity_kwh"].mean()
b002_3am_std = b002_3am["electricity_kwh"].std()

threshold_3am = b002_3am_mean + 2 * b002_3am_std
# B002: 2 AM electricity baseline

b002_2am = df[
    (df["building_id"] == "B002") &
    (df["hour"] == 2)
]

b002_2am_mean = b002_2am["electricity_kwh"].mean()
b002_2am_std = b002_2am["electricity_kwh"].std()

threshold_2am = b002_2am_mean + 2 * b002_2am_std

print("\nB002 2 AM Electricity Threshold:")
print(threshold_2am)


print("\nRecords Above 3 AM Threshold:")

# B002: Hour-specific 3 AM electricity detection

df["electricity_3am_anomaly"] = (
    (df["building_id"] == "B002") &
    (df["hour"] == 3) &
    (df["electricity_kwh"] > threshold_3am)
)
df["electricity_2am_anomaly"] = (
    (df["building_id"] == "B002") &
    (df["hour"] == 2) &
    (df["electricity_kwh"] > threshold_2am)
)
print(df[
    (df["building_id"] == "B002") &
    (df["hour"] == 3) &
    (df["electricity_kwh"] > threshold_3am)
][
    ["timestamp", "occupancy", "electricity_kwh"]
].to_string(index=False))


# B003 normal daytime lighting statistics

b003_day = df[
    (df["building_id"] == "B003") &
    (df["hour"].between(8, 18)) 
]

print("\nB003 Normal Daytime Lighting Statistics:")

print("Average:")
print(b003_day["lighting_consumption_kwh"].mean())

print("\nMaximum:")
print(b003_day["lighting_consumption_kwh"].max())

print("\nStandard Deviation:")
print(b003_day["lighting_consumption_kwh"].std())


# Compare normal and anomalous lighting readings

print("\nActual Lighting Anomaly:")

print(df[
    (df["building_id"] == "B003") &
    (df["timestamp"] == "2026-10-24 11:00:00")
][
    ["timestamp", "occupancy",
     "lighting_consumption_kwh"]
].to_string(index=False))

print("\nNormal B003 Readings at 11 AM:")

print(df[
    (df["building_id"] == "B003") &
    (df["hour"] == 11) &
    (df["ground_truth_anomaly"] == 0)
][
    ["timestamp", "occupancy",
     "lighting_consumption_kwh"]
].head(10).to_string(index=False))



# B003: Low occupancy at 11 AM

b003_low_occupancy = df[
    (df["building_id"] == "B003") &
    (df["hour"] == 11) &
    (df["occupancy"] <= 5) 
    
]

print("\nB003 Low Occupancy Lighting Statistics:")

print("Average:")
print(b003_low_occupancy["lighting_consumption_kwh"].mean())

print("\nMaximum:")
print(b003_low_occupancy["lighting_consumption_kwh"].max())

print("\nStandard Deviation:")
print(b003_low_occupancy["lighting_consumption_kwh"].std())


# Context-based lighting anomaly detection

lighting_threshold = (
    b003_low_occupancy["lighting_consumption_kwh"].mean()
    + 1.5 * b003_low_occupancy["lighting_consumption_kwh"].std()
)

print("\nB003 Low Occupancy Lighting Threshold:")
print(lighting_threshold)

df["lighting_anomaly"] = (
    (df["building_id"] == "B003") &
    (df["hour"]==11) &
    (df["occupancy"] <= 5) &
    (df["lighting_consumption_kwh"] > lighting_threshold)
)

print("\nLighting Anomalies Detected:")

print(df[df["lighting_anomaly"] == True][
    ["timestamp", "building_id", "occupancy",
     "lighting_consumption_kwh"]
].to_string(index=False))


# Combine ML and context-based anomaly detection

df["hybrid_anomaly"] = (
    (df["predicted_anomaly"] == -1) |
    df["water_anomaly"] |
    df["electricity_anomaly"] |
    df["electricity_3am_anomaly"] |
    df["electricity_2am_anomaly"] |
    df["lighting_anomaly"]
)

print("\nTotal Hybrid Anomalies Detected:")
print(df["hybrid_anomaly"].sum())

print("\nHybrid Detected Records:")

print(df[df["hybrid_anomaly"] == True][
    ["timestamp", "building_id",
     "ground_truth_anomaly", "anomaly_reason"]
].to_string(index=False))

from sklearn.metrics import confusion_matrix, classification_report

y_true = df["ground_truth_anomaly"]
y_hybrid = df["hybrid_anomaly"].astype(int)

print("\nHybrid Confusion Matrix:")
print(confusion_matrix(y_true, y_hybrid))

print("\nHybrid Classification Report:")
print(classification_report(y_true, y_hybrid, zero_division=0))

# Save hybrid anomaly detection results
df.to_csv("data/hybrid_anomaly_results.csv", index=False)

print("\nHybrid Anomaly Results Saved Successfully!")