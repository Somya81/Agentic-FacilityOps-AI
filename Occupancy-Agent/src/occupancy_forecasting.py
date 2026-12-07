
import pandas as pd
from pathlib import Path
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import numpy as np

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "raw" / "occupancy_dataset.csv"
OUTPUT_DIR = BASE_DIR / "data" / "processed"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(INPUT_FILE)
df["timestamp"] = pd.to_datetime(df["timestamp"])

# Create time-based features
df["hour"] = df["timestamp"].dt.hour
df["day_of_week"] = df["timestamp"].dt.dayofweek
df["day"] = df["timestamp"].dt.day

features = [
    "hour", "day_of_week", "day",
    "capacity", "building_id", "floor_id", "room_type"
]

X = pd.get_dummies(df[features])
y = df["occupancy_count"]

# Chronological 80-20 split
split = int(len(df) * 0.8)

X_train, X_test = X.iloc[:split], X.iloc[split:]
y_train, y_test = y.iloc[:split], y.iloc[split:]

# Train model
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42,
    n_jobs=-1
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

# Evaluation
mae = mean_absolute_error(y_test, predictions)
rmse = np.sqrt(mean_squared_error(y_test, predictions))
r2 = r2_score(y_test, predictions)

print("Occupancy Forecasting Completed!")
print("MAE:", round(mae, 2))
print("RMSE:", round(rmse, 2))
print("R2 Score:", round(r2, 3))

# Save forecast results
forecast = df.iloc[split:].copy()
forecast["predicted_occupancy"] = predictions.round().astype(int)

output_file = OUTPUT_DIR / "occupancy_forecast.csv"
forecast.to_csv(output_file, index=False)

print("\nForecast Preview:")
print(forecast[
    ["timestamp", "building_id", "room_id",
     "occupancy_count", "predicted_occupancy"]
].head())

print("\nSaved at:", output_file)
