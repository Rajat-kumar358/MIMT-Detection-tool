from flask import Blueprint, jsonify, request
from app.config import Config
from app.utils import now_str

from app.services.tshark_capture import run_tshark_capture
from app.services.mitm_rules import detect_mitm_rules
from app.services.feature_extractor import extract_features
from app.services.ml_engine import predict_anomaly

from app.database.db import insert_packet, insert_alert, insert_session, insert_ml_prediction

capture_bp = Blueprint("capture_bp", __name__)


@capture_bp.post("/capture/start")
def capture_start():
    body = request.get_json(silent=True) or {}

    interface_index = body.get("interface_index", Config.TSHARK_INTERFACE_INDEX)
    packet_limit = int(body.get("packet_limit", Config.CAPTURE_PACKET_LIMIT))
    duration_seconds = int(body.get("duration_seconds", Config.CAPTURE_TIMEOUT_SECONDS))

    insert_session(
        {
            "timestamp": now_str(),
            "interface_index": str(interface_index),
            "packet_limit": packet_limit,
            "duration_seconds": duration_seconds,
            "status": "STARTED",
        }
    )

    capture = run_tshark_capture(interface_index, packet_limit, duration_seconds)

    if not capture["ok"]:
        insert_session(
            {
                "timestamp": now_str(),
                "interface_index": str(interface_index),
                "packet_limit": packet_limit,
                "duration_seconds": duration_seconds,
                "status": "FAILED",
            }
        )
        return jsonify(capture), 500

    packets = capture.get("packets", [])

    # Store packets in DB
    for p in packets:
        insert_packet(p)

    # MITM rule detections
    alerts = detect_mitm_rules(packets)
    for a in alerts:
        insert_alert(a)

    # ML anomaly prediction
    features = extract_features(packets)
    ml_pred = predict_anomaly(features)
    insert_ml_prediction(ml_pred)

    insert_session(
        {
            "timestamp": now_str(),
            "interface_index": str(interface_index),
            "packet_limit": packet_limit,
            "duration_seconds": duration_seconds,
            "status": "COMPLETED",
        }
    )

    return jsonify(
        {
            "ok": True,
            "meta": capture.get("meta", {}),
            "captured_packets": len(packets),
            "alerts_generated": len(alerts),
            "ml_prediction": ml_pred,
        }
    )
