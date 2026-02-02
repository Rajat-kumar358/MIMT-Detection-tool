from flask import Blueprint, jsonify
from app.database.db import get_connection

ml_bp = Blueprint("ml_bp", __name__)


@ml_bp.get("/ml/history")
def ml_history():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM ml_predictions ORDER BY id DESC LIMIT 100")
    rows = [dict(r) for r in cur.fetchall()]
    conn.close()

    return jsonify({"ok": True, "history": rows})
