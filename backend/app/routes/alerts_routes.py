from flask import Blueprint, jsonify
from app.database.db import get_connection

alerts_bp = Blueprint("alerts_bp", __name__)


@alerts_bp.get("/alerts")
def alerts():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM alerts ORDER BY id DESC LIMIT 200")
    rows = [dict(r) for r in cur.fetchall()]
    conn.close()

    return jsonify({"ok": True, "alerts": rows})
