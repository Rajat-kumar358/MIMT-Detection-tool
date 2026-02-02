import os
import joblib
import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler

from app.config import Config
from app.utils import now_str


def ensure_model_exists():
    """
    If no model exists, create a basic IsolationForest trained on synthetic "normal" data.
    This makes the tool runnable instantly.
    """
    if os.path.exists(Config.MODEL_PATH) and os.path.exists(Config.SCALER_PATH):
        return

    # Synthetic normal network baseline
    # [avg_len, unique_src, unique_dst, unique_macs, proto_variety]
    normal_data = np.array(
        [
            [500, 10, 20, 15, 5],
            [650, 15, 30, 18, 6],
            [450, 8, 15, 12, 4],
            [800, 20, 40, 25, 7],
            [300, 6, 10, 8, 3],
            [550, 12, 22, 16, 5],
            [700, 18, 35, 22, 6],
            [480, 9, 14, 11, 4],
        ],
        dtype=float,
    )

    scaler = StandardScaler()
    X = scaler.fit_transform(normal_data)

    model = IsolationForest(
        n_estimators=200,
        contamination=0.15,
        random_state=42,
    )
    model.fit(X)

    os.makedirs("app/models", exist_ok=True)
    joblib.dump(model, Config.MODEL_PATH)
    joblib.dump(scaler, Config.SCALER_PATH)


def predict_anomaly(features):
    ensure_model_exists()

    model = joblib.load(Config.MODEL_PATH)
    scaler = joblib.load(Config.SCALER_PATH)

    X = scaler.transform(features)

    # IsolationForest: -1 anomaly, 1 normal
    pred = model.predict(X)[0]

    # Score: decision_function higher = more normal
    decision = model.decision_function(X)[0]

    # Convert to 0-1 risk score (simple mapping)
    # Low decision => high risk
    risk = float(np.clip(1.0 - (decision + 0.5), 0.0, 1.0))

    label = "NORMAL" if pred == 1 else "ANOMALY"

    return {
        "timestamp": now_str(),
        "anomaly_score": risk,
        "label": label,
        "details": f"IsolationForest decision={decision:.4f}",
    }
