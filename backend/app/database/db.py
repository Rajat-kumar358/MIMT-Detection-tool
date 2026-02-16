import sqlite3
import os
from app.config import Config


def _absolute_db_path():
    """
    ✅ Fix for Windows:
    Always use absolute DB path so all routes read/write the SAME database.
    """
    # If path is already absolute, return as is
    if os.path.isabs(Config.DB_PATH):
        return Config.DB_PATH

    # Make it absolute based on current working directory
    return os.path.abspath(Config.DB_PATH)


def get_connection():
    db_path = _absolute_db_path()

    # ✅ Debug print (shows once per request, helps confirm DB location)
    print(f"✅ SQLite DB in use: {db_path}")

    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()
    cur = conn.cursor()

    with open("app/database/schema.sql", "r", encoding="utf-8") as f:
        schema = f.read()

    cur.executescript(schema)
    conn.commit()
    conn.close()


def insert_packet(packet):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO packets(timestamp, src_ip, dst_ip, src_mac, dst_mac, protocol, length, info)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            packet.get("timestamp"),
            packet.get("src_ip"),
            packet.get("dst_ip"),
            packet.get("src_mac"),
            packet.get("dst_mac"),
            packet.get("protocol"),
            int(packet.get("length") or 0),
            packet.get("info") or "",
        ),
    )

    conn.commit()
    conn.close()


def insert_alert(alert):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO alerts(timestamp, alert_type, severity, score, message)
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            alert.get("timestamp"),
            alert.get("alert_type"),
            alert.get("severity"),
            float(alert.get("score") or 0),
            alert.get("message") or "",
        ),
    )

    conn.commit()
    conn.close()


def insert_session(session):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO sessions(timestamp, interface_index, packet_limit, duration_seconds, status)
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            session.get("timestamp"),
            session.get("interface_index"),
            int(session.get("packet_limit") or 0),
            int(session.get("duration_seconds") or 0),
            session.get("status") or "UNKNOWN",
        ),
    )

    conn.commit()
    conn.close()


def insert_ml_prediction(pred):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO ml_predictions(timestamp, anomaly_score, label, details)
        VALUES (?, ?, ?, ?)
        """,
        (
            pred.get("timestamp"),
            float(pred.get("anomaly_score") or 0),
            pred.get("label") or "UNKNOWN",
            pred.get("details") or "",
        ),
    )

    conn.commit()
    conn.close()
