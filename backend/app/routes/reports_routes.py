from flask import Blueprint, jsonify
from app.services.report_generator import generate_report

reports_bp = Blueprint("reports_bp", __name__)


@reports_bp.get("/reports/summary")
def reports_summary():
    report = generate_report()
    return jsonify({"ok": True, "report": report})
