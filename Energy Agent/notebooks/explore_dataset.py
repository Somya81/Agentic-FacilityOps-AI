
import pandas as pd

df = pd.read_csv("data/facility_energy_dataset.csv")

# Convert timestamp into datetime format
df["timestamp"]=pd.to_datetime(df["timestamp"])
print("Timestamp Data Type:")
print(df["timestamp"].dtype)

print(df.head())

print("Dataset shape:")
print(df.shape)

print("\nDataset Information:")
print(df.info())

print("\nMissing Value:")
print(df.isnull().sum())

print("\nAnomaly Count:")
print(df["ground_truth_anomaly"].value_counts())


print("\nAnomaly Records:")
anomalies=df[df["ground_truth_anomaly"]==1]

print(anomalies[[
    "timestamp",
    "building_id",
    "occupancy",
    "electricity_kwh",
    "water_liter",
    "anomaly_reason"
]])


print("\nDetailed Anomaly Records:")

print(anomalies[[
    "timestamp",
    "building_id",
    "occupancy",
    "temperature_c",
    "electricity_kwh",
    "hvac_consumption_kwh",
    "lighting_consumption_kwh",
    "water_liter",
    "anomaly_reason"
]].to_string(index=False))

print("\nBuilding-wise Record Count:")
print(df["building_id"].value_counts())

# Building-wise electricity consumption
print("\nTotal Electricity Consumption by Building:")
building_energy=df.groupby("building_id")["electricity_kwh"].sum()
print(building_energy.round(2))

# Average electricity consumption
print("\nAverage Hourly Electricity Consumption:")
average_energy=df.groupby("building_id")["electricity_kwh"].mean()
print(average_energy.round(2))

# building-wise water consumption
print("\nTotal Water Consumption by Building:")
building_water=df.groupby("building_id")["water_liter"].sum()
print(building_water.round(2))

# Average occupancy (kyuki kitn log the woh pata kre)
print("\nAverage Occupancy by Building:")
average_occupancy=df.groupby("building_id")["occupancy"].mean()
print(average_occupancy.round(2))

# Per-person electricity consumption (kyuki humo abhi yeh declare nhi krna exact problem h ky)
print("\nAverage Electricity Consumption per Person:")
energy_per_person=(
    df.groupby("building_id")["electricity_kwh"].mean()/
    df.groupby("building_id")["occupancy"].mean()
)
print(energy_per_person)

# Building-wise temperature analysis(Temperature bhi electricity consumption, especially HVAC usage, ko affect karta hai)
print("\nAverage Temperature by Building:")
average_temperature=df.groupby("building_id")["temperature_c"].mean()
print(average_temperature.round(2))

# HVAC consumption by building
# ( har building mein average kitni electricity HVAC (heating, ventilation and air conditioning) mein use ho rahi hai.)
print("\nAverage HVAC Consumption by Building:")
average_hvac=df.groupby("building_id")["hvac_consumption_kwh"].mean()
print(average_hvac.round(2))

# Lighting consumption
print("\nAverage Lighting Consumption by Building:")
average_lighting = df.groupby("building_id")["lighting_consumption_kwh"].mean()
print(average_lighting.round(2))

# Other electricity consumption
print("\nAverage Other Consumption by Building:")
average_other = df.groupby("building_id")["other_consumption_kwh"].mean()
print(average_other.round(2))

# combined analysis
print("\nElectricity Consumption Breakdown:")

breakdown = df.groupby("building_id")[[
    "electricity_kwh",
    "hvac_consumption_kwh",
    "lighting_consumption_kwh",
    "other_consumption_kwh"
]].mean()

print(breakdown.round(2).to_string())

# Anomaly records comaparsion
print("\nAverage Electricity: Normal vs Anomaly")

comparison = df.groupby("ground_truth_anomaly")[[
    "electricity_kwh",
    "hvac_consumption_kwh",
    "lighting_consumption_kwh",
    "water_liter"
]].mean()

print(comparison.round(2).to_string())

# Anomaly reasons count
print("\nAnomaly Type Count:")

anomaly_types = df[df["ground_truth_anomaly"] == 1]["anomaly_reason"].value_counts()

print(anomaly_types.to_string())

# Hour-wise electricity consumption
print("\nHour-wise Average Electricity Consumption:")
df["hour"] = df["timestamp"].dt.hour
hourly_energy = df.groupby("hour")["electricity_kwh"].mean()
print(hourly_energy.round(2).to_string())

# Building-wise Hourly Electricity Consumption
print("\nBuilding-wise Hourly Electricity Consumption:")
building_hourly = df.groupby(
    ["building_id", "hour"]
)["electricity_kwh"].mean()
print(building_hourly.round(2).to_string())

# Night-time energy consumption
print("\nNight-time Electricity Consumption:")
night_data = df[df["hour"].between(0, 5)]
night_energy = night_data.groupby("building_id")["electricity_kwh"].mean()
print(night_energy.round(2))

# Night-time occupancy
print("\nNight-time Average Occupancy:")
night_occupancy = night_data.groupby("building_id")["occupancy"].mean()
print(night_occupancy.round(2))

# Night-time HVAC consumption
print("\nNight-time HVAC Consumption:")
night_hvac = night_data.groupby("building_id")["hvac_consumption_kwh"].mean()
print(night_hvac.round(2))

# Night-time lighting consumption
print("\nNight-time Lighting Consumption:")
night_lighting = night_data.groupby("building_id")["lighting_consumption_kwh"].mean()
print(night_lighting.round(2))

# Night-time other consumption
print("\nNight-time Other Consumption:")
night_other = night_data.groupby("building_id")["other_consumption_kwh"].mean()
print(night_other.round(2))


# Building-wise Average Electricity Consumption
import matplotlib.pyplot as plt
print("\nBuilding-wise Average Electricity Graph:")
average_energy.plot(kind="bar",title="Average Electricity Consumption by Building")
plt.xlabel("Building")
plt.ylabel("Average Electricity (kWh)")
plt.xticks(rotation=0)

plt.tight_layout()
plt.show()


# Hour-wise Electricity Consumption
print("\nHour-wise Electricity Consumption Graph:")

hourly_energy.plot(
    kind="line",
    marker="o",
    title="Average Electricity Consumption by Hour"
)

plt.xlabel("Hour of the Day")
plt.ylabel("Average Electricity (kWh)")
plt.xticks(range(0, 24))
plt.grid(True)
plt.tight_layout()
plt.show()


# Building-wise hourly comparison
print("\nBuilding-wise Hourly Electricity Graph:")

for building in df["building_id"].unique():
    building_data = df[df["building_id"] == building]

    hourly_data = building_data.groupby("hour")["electricity_kwh"].mean()

    plt.plot(hourly_data.index, hourly_data.values, marker="o", label=building)

plt.xlabel("Hour of the Day")
plt.ylabel("Average Electricity (kWh)")
plt.title("Building-wise Hourly Electricity Consumption")
plt.xticks(range(0, 24))
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.show()

# Temperature vs HVAC Consumption
print("\nTemperature vs HVAC Consumption:")

temperature_hvac = df.groupby("temperature_c")["hvac_consumption_kwh"].mean()

plt.figure(figsize=(8, 5))

plt.scatter(
    df["temperature_c"],
    df["hvac_consumption_kwh"],
    alpha=0.5
)

plt.xlabel("Temperature (°C)")
plt.ylabel("HVAC Consumption (kWh)")
plt.title("Temperature vs HVAC Consumption")

plt.grid(True)
plt.tight_layout()
plt.show()

print("\nTemperature and HVAC Correlation:")

# Correlation check karenge
print("\nTemperature and HVAC Correlation:")

correlation = df["temperature_c"].corr(
    df["hvac_consumption_kwh"]
)

print(round(correlation, 2))

# Occupancy vs Electricity Consumption
print("\nOccupancy and Electricity Correlation:")

correlation = df["occupancy"].corr(
    df["electricity_kwh"]
)

print(round(correlation, 2))

# Electricity vs Occupancy Graph
plt.figure(figsize=(8, 5))

plt.scatter(
    df["occupancy"],
    df["electricity_kwh"],
    alpha=0.5
)

plt.xlabel("Occupancy")
plt.ylabel("Electricity Consumption (kWh)")
plt.title("Occupancy vs Electricity Consumption")

plt.grid(True)
plt.tight_layout()
plt.show()

# Normal vs anomaly electricity
print("\nNormal vs Anomaly Electricity Consumption:")

comparison = df.groupby("ground_truth_anomaly")["electricity_kwh"].mean()

print(comparison.round(2))