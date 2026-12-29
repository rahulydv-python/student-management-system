from flask import Flask
from config import Config

def create_app():

    app = Flask(__name__)

    app.config.from_object(Config)

    @app.route('/')
    def home():
        return "Welcome to Student Management System"

    return app