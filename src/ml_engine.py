import joblib
import numpy as np

from src.utils import TIME_MAPPING


model = joblib.load(
    "models/scoring_model.pkl"
)


def predict_success(option):

    features = np.array([
        [
            option["benefit"],
            option["risk"],
            option["feasibility"],
            TIME_MAPPING.get(
                option["time_horizon"],
                5
            )
        ]
    ])

    prediction = model.predict(features)[0]

    probability = model.predict_proba(features)[0][1]

    return prediction, round(probability * 100, 2)