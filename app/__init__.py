
from flask import Flask
import os
from dotenv import load_dotenv
from app.routes.auth import auth_bp
from app.routes.sinistros import sinistros_bp

load_dotenv()


def criar_app():
    app = Flask(__name__, template_folder='templates', static_folder='static')
    app.secret_key = os.getenv("chave_secreta")
    
    app.register_blueprint(auth_bp)
    app.register_blueprint(sinistros_bp)
    
    return app
