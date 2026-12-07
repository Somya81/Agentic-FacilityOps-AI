
import pandas as pd
import joblib

from pathlib import Path
from sklearn.model_selection import StratifiedGroupKFold
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    precision_score,
    recall_score,
    f1_score
)

# 1. Load Dataset
PROJECT_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = (
    PROJECT_DIR / "data" / "processed"
    / "FacilityOps_Maintenance_Simulated_Dataset.csv"
)

MODEL_DIR = PROJECT_DIR / "models"
MODEL_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA_PATH)

# 2. Select Features and Target
features = [
    "temperature", "vibration", "pressure",
    "load_percentage", "runtime_hours",
    "asset_age_years", "days_since_maintenance",
    "asset_type", "building_id"
]

X = df[features]
y = df["failure_within_24h"]

numerical_features = [
    "temperature", "vibration", "pressure",
    "load_percentage", "runtime_hours",
    "asset_age_years", "days_since_maintenance"
]

categorical_features = ["asset_type", "building_id"]

# 3. Preprocessing
preprocessor = ColumnTransformer([
    ("num", StandardScaler(), numerical_features),
    ("cat", OneHotEncoder(handle_unknown="ignore"), categorical_features)
])

# 4. Split by Asset
splitter = StratifiedGroupKFold(
    n_splits=5, shuffle=True, random_state=42
)

train_idx, test_idx = next(
    splitter.split(X, y, groups=df["asset_id"])
)

X_train, X_test = X.iloc[train_idx], X.iloc[test_idx]
y_train, y_test = y.iloc[train_idx], y.iloc[test_idx]

# 5. Train and Compare Models
models = {
    "Logistic Regression": LogisticRegression(
        class_weight="balanced",
        max_iter=1000,
        random_state=42
    ),
    "Random Forest": RandomForestClassifier(
        n_estimators=200,
        class_weight="balanced",
        random_state=42,
        n_jobs=-1
    )
}

best_model = None
best_score = -1
best_name = ""

for name, classifier in models.items():

    pipeline = Pipeline([
        ("preprocessor", preprocessor),
        ("classifier", classifier)
    ])

    pipeline.fit(X_train, y_train)
    predictions = pipeline.predict(X_test)

    precision = precision_score(y_test, predictions, zero_division=0)
    recall = recall_score(y_test, predictions, zero_division=0)
    f1 = f1_score(y_test, predictions, zero_division=0)

    print(f"\n--- {name} ---")
    print("Precision:", round(precision, 3))
    print("Recall:", round(recall, 3))
    print("F1 Score:", round(f1, 3))
    print("Confusion Matrix:")
    print(confusion_matrix(y_test, predictions))
    print(classification_report(y_test, predictions, zero_division=0))

    if f1 > best_score:
        best_score = f1
        best_model = pipeline
        best_name = name

# 6. Save Best Model
model_path = MODEL_DIR / "predictive_maintenance_model.pkl"
joblib.dump(best_model, model_path)

print("\n--- BEST MODEL ---")
print("Model:", best_name)
print("F1 Score:", round(best_score, 3))
print("Saved at:", model_path)
