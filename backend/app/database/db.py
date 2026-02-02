import sqlite3
from app.config import Config


def get_connection():
    conn = sqlite3.connect(Config.DB_PATH)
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
            packet.get("length"),
            packet.get("info"),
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
            alert.get("score"),
            alert.get("message"),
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
            session.get("packet_limit"),
            session.get("duration_seconds"),
            session.get("status"),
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
            pred.get("anomaly_score"),
            pred.get("label"),
            pred.get("details"),
        ),
    )

    conn.commit()
    conn.close()
