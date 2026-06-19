import sys
import os

# Add project root to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from xgboost import XGBRegressor
import joblib

from utils.features import create_features

# Load dataset
df = pd.read_csv("E:/labtec/dynamic_pricing_engine/data/pricing_data.csv")

# Feature engineering
df = create_features(df)

# Encode categorical columns
cat_cols = ["time_of_day", "day_of_week", "weather", "traffic_level"]

encoders = {}
for col in cat_cols:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    encoders[col] = le

# Features and target
X = df.drop("final_price", axis=1)
y = df["final_price"]

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Model
model = XGBRegressor(n_estimators=200, learning_rate=0.1, max_depth=6)

model.fit(X_train, y_train)

# Save model
joblib.dump(model, "model.pkl")
joblib.dump(encoders, "encoders.pkl")

print("✅ Model trained and saved!")