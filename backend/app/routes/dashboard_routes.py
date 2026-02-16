from flask import Blueprint, jsonify
from app.database.db import get_connection

dashboard_bp = Blueprint("dashboard_bp", __name__)


@dashboard_bp.get("/dashboard")
def dashboard():
    conn = get_connection()
    cur = conn.cursor()

    # ✅ Count Packets
    cur.execute("SELECT COUNT(*) AS c FROM packets")
    packets_count = cur.fetchone()["c"]

    # ✅ Count Alerts
    cur.execute("SELECT COUNT(*) AS c FROM alerts")
    alerts_count = cur.fetchone()["c"]

    # ✅ Count ML Predictions
    cur.execute("SELECT COUNT(*) AS c FROM ml_predictions")
    ml_count = cur.fetchone()["c"]

    # ✅ Get last 10 alerts
    cur.execute("SELECT * FROM alerts ORDER BY id DESC LIMIT 10")
    recent_alerts = [dict(r) for r in cur.fetchall()]

    conn.close()

    return jsonify(
        {
            "ok": True,
            "stats": {
                "packets": packets_count,
                "alerts": alerts_count,
                "ml_predictions": ml_count,
            },
            "recent_alerts": recent_alerts,
        }
    )
