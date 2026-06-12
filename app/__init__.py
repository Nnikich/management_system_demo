from flask import Flask, render_template
from app.models import db
from app.api import api_bp
from app.admin import admin_bp
from app.socket_events import socketio
import os

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'secret!'
    
    # Dynamically determine the database path
    basedir = os.path.abspath(os.path.dirname(__file__))
    project_dir = os.path.dirname(basedir)
    data_dir = os.path.join(project_dir, 'data')
    os.makedirs(data_dir, exist_ok=True)
    db_path = os.path.join(data_dir, 'warehouse.db')
    
    app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{db_path}'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    db.init_app(app)
    socketio.init_app(app)
    
    app.register_blueprint(api_bp)
    app.register_blueprint(admin_bp)
    
    @app.route('/')
    def mobile():
        return render_template('mobile.html')
    
    return app