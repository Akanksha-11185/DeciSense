import pandas as pd

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

import joblib
import os

os.makedirs("models", exist_ok=True)


df = pd.read_csv("data/career_cases.csv")

X = df[
    [
        "benefit",
        "risk",
        "feasibility",
        "time_score"
    ]
]

y = df["outcome"]


X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = RandomForestClassifier()

model.fit(X_train, y_train)

joblib.dump(
    model,
    "models/scoring_model.pkl"
)

print("✅ Model trained and saved.")