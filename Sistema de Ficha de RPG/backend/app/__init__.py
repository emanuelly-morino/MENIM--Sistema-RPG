import os
from flask import Flask, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_cors import CORS

db = SQLAlchemy()
migrate = Migrate()

def create_app(config=None):
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL", "sqlite:///rpg.db")
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "development-only")
    if config:
        app.config.update(config)

    db.init_app(app)
    migrate.init_app(app, db)
    CORS(app, resources={r"/api/*": {"origins": os.getenv("CORS_ORIGINS", "*").split(",")}})

    from .models import seed_database
    from .routes import register_routes
    register_routes(app)

    @app.errorhandler(400)
    def bad_request(error):
        return jsonify(error={"message": str(error.description)}), 400

    @app.errorhandler(404)
    def not_found(error):
        return jsonify(error={"message": "Recurso não encontrado"}), 404

    @app.errorhandler(422)
    @app.errorhandler(500)
    def application_error(error):
        description = getattr(error, "description", str(error))
        return jsonify(error={"message": description}), getattr(error, "code", 500)

    with app.app_context():
        db.create_all()
        try:
            seed_database()
        except Exception:
            db.session.rollback()

    return app


