from flask import Flask
from flask_cors import CORS

from app.routes.dashboard_routes import dashboard_bp
from app.routes.capture_routes import capture_bp
from app.routes.alerts_routes import alerts_bp
from app.routes.ml_routes import ml_bp
from app.routes.reports_routes import reports_bp
from app.routes.packets_routes import packets_bp

from app.database.db import init_db


def create_app():
    app = Flask(__name__)
    CORS(app)

    app.config.from_object("app.config.Config")

    init_db()

    app.register_blueprint(dashboard_bp, url_prefix="/api")
    app.register_blueprint(capture_bp, url_prefix="/api")
    app.register_blueprint(alerts_bp, url_prefix="/api")
    app.register_blueprint(ml_bp, url_prefix="/api")
    app.register_blueprint(reports_bp, url_prefix="/api")
    app.register_blueprint(packets_bp, url_prefix="/api")

    return app
