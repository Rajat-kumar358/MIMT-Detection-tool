from app.database.db import get_connection


def generate_report():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT COUNT(*) as c FROM packets")
    packets_count = cur.fetchone()["c"]

    cur.execute("SELECT COUNT(*) as c FROM alerts")
    alerts_count = cur.fetchone()["c"]

    cur.execute("SELECT COUNT(*) as c FROM sessions")
    sessions_count = cur.fetchone()["c"]

    cur.execute("SELECT * FROM alerts ORDER BY id DESC LIMIT 10")
    last_alerts = [dict(row) for row in cur.fetchall()]

    conn.close()

    return {
        "packets_captured": packets_count,
        "alerts_generated": alerts_count,
        "sessions": sessions_count,
        "last_alerts": last_alerts,
    }
