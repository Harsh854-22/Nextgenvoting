from flask import Flask
from flask_cors import CORS
from .config import Config
from .database import supabase

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    CORS(app)

    # Initialize Supabase
    supabase.init_app(app)

    from .routes.auth import auth_bp
    from .routes.voting import voting_bp
    from .routes.admin import admin_bp

    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(voting_bp, url_prefix='/voting')
    app.register_blueprint(admin_bp, url_prefix='/admin')

    return app
