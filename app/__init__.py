from flask import Flask
from .config import Config
from .extensions import db, migrate
from .api import bp as api_bp
from . import errors

def create_app(config_class=Config):
    app = Flask(__name__, instance_relative_config=False)
    app.config.from_object(config_class)

    # init extensions
    db.init_app(app)
    migrate.init_app(app, db)

    # register blueprints
    app.register_blueprint(api_bp, url_prefix="/api")

    return app
