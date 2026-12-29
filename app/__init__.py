from flask import Flask
from config import Config

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Authentication Blueprint
    from app.auth.routes import auth
    app.register_blueprint(auth)

    # Admin Blueprint
    from app.admin.routes import admin
    app.register_blueprint(admin)

    @app.route('/')
    def home():
        return "Welcome to Student Management System"

    return app