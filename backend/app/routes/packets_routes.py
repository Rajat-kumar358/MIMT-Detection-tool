from flask import Blueprint, jsonify
from app.database.db import get_connection

packets_bp = Blueprint("packets_bp", __name__)


@packets_bp.get("/packets")
def packets():
    """
    Returns last 300 packets stored in DB
    """
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM packets ORDER BY id DESC LIMIT 300")
    rows = [dict(r) for r in cur.fetchall()]
    conn.close()

    return jsonify({"ok": True, "packets": rows})
