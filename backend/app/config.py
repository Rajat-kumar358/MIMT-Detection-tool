class Config:
    # ✅ Windows Tshark Interface = 5 (Wi-Fi)
    TSHARK_INTERFACE_INDEX = "5"

    # Capture settings
    CAPTURE_PACKET_LIMIT = 200
    CAPTURE_TIMEOUT_SECONDS = 15

    # SQLite DB
    DB_PATH = "app/database/mitm_shield.db"

    # ML models storage
    MODEL_PATH = "app/models/mitm_model.pkl"
    SCALER_PATH = "app/models/scaler.pkl"
