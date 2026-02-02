from flask import Blueprint, jsonify
from app.database.db import get_connection

dashboard_bp = Blueprint("dashboard_bp", __name__)


@dashboard_bp.get("/dashboard")
def dashboard():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT COUNT(*) AS c FROM packets")
    packets = cur.fetchone()["c"]

    cur.execute("SELECT COUNT(*) AS c FROM alerts")
    alerts = cur.fetchone()["c"]

    cur.execute("SELECT COUNT(*) AS c FROM ml_predictions")
    ml = cur.fetchone()["c"]

    cur.execute("SELECT * FROM alerts ORDER BY id DESC LIMIT 6")
    recent_alerts = [dict(r) for r in cur.fetchall()]

    conn.close()

    return jsonify(
        {
            "ok": True,
            "stats": {
                "packets": packets,
                "alerts": alerts,
                "ml_predictions": ml,
            },
            "recent_alerts": recent_alerts,
        }
    )
