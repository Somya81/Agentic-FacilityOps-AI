import pandas as pd

# Load dataset
df = pd.read_csv("data/facility_energy_dataset.csv")

# Convert timestamp to datetime
df["timestamp"] = pd.to_datetime(df["timestamp"])

# Sort data by timestamp
df = df.sort_values("timestamp")

print("Dataset Loaded Successfully!")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

# Select one building
building_data = df[df["building_id"] == "B001"].copy()

# Keep only timestamp and electricity consumption
forecast_data = building_data[
    ["timestamp", "electricity_kwh"]
].copy()

print("\nB001 Electricity Consumption:")
print(forecast_data.head(10))

print("\nTotal Records:", len(forecast_data))

# Extract time-based features
forecast_data["hour"] = forecast_data["timestamp"].dt.hour

forecast_data["day"] = forecast_data["timestamp"].dt.day

forecast_data["day_of_week"] = forecast_data["timestamp"].dt.dayofweek

print("\nForecasting Features:")
print(forecast_data.head(10))

# Split data into training and testing sets

train_size = int(len(forecast_data) * 0.8)

train_data = forecast_data.iloc[:train_size]
test_data = forecast_data.iloc[train_size:]

print("Training Records:", len(train_data))
print("Testing Records:", len(test_data))

# Select input features
features = ["hour", "day", "day_of_week"]

X_train = train_data[features]
X_test = test_data[features]

# Select target variable
y_train = train_data["electricity_kwh"]
y_test = test_data["electricity_kwh"]

print("Training Features Shape:", X_train.shape)
print("Testing Features Shape:", X_test.shape)

print("Training Target Shape:", y_train.shape)
print("Testing Target Shape:", y_test.shape)


# Random Forest Regression Model
# (ek Machine Learning algorithm hai jo multiple decision trees banata hai aur unki predictions combine karke numerical value predict karta hai.)

from sklearn.ensemble import RandomForestRegressor

# Create the forecasting model
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

# Train the model
model.fit(X_train, y_train)

print("Energy Forecasting Model Trained Successfully!")

# Predict electricity consumption
predictions = model.predict(X_test)

# Display actual vs predicted values
comparison = pd.DataFrame({
    "Actual Electricity (kWh)": y_test.values,
    "Predicted Electricity (kWh)": predictions
})

print("\nActual vs Predicted Electricity Consumption:")
print(comparison.head(10))

from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# Calculate evaluation metrics
mae = mean_absolute_error(y_test, predictions)

mse = mean_squared_error(y_test, predictions)

rmse = mse ** 0.5

r2 = r2_score(y_test, predictions)

print("\nForecasting Model Evaluation:")
print("MAE:", mae)
print("MSE:", mse)
print("RMSE:", rmse)
print("R2 Score:", r2)

import matplotlib.pyplot as plt

plt.figure(figsize=(12, 5))

plt.plot(
    y_test.values[:48],
    label="Actual Electricity"
)

plt.plot(
    predictions[:48],
    label="Predicted Electricity"
)

plt.title("Actual vs Predicted Electricity Consumption - B001")
plt.xlabel("Test Records (Hourly)")
plt.ylabel("Electricity Consumption (kWh)")

plt.legend()
plt.grid(True)

plt.show()

# Save forecasting results
comparison.to_csv(
    "data/energy_forecast_results.csv",
    index=False
)

print("\nEnergy Forecast Results Saved Successfully!")