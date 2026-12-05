"""Application factory untuk lab gitleaks."""
from flask import Flask

from app.extensions import init_app as init_db
from config import Config


def create_app(config_object=Config):
    app = Flask(__name__)
    app.config.from_object(config_object)

    init_db(app)

    from app.Routes.auth_routes import auth_bp
    from app.Routes.book_routes import books_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(books_bp)
    return app
