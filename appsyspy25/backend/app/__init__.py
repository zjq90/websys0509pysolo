from flask import Flask
from flask_cors import CORS
from app.models.database import init_db

def create_app():
    app = Flask(__name__)
    CORS(app)
    
    app.config['DATABASE_PATH'] = 'data/lottery.db'
    
    init_db(app.config['DATABASE_PATH'])
    
    from app.api import api_bp
    app.register_blueprint(api_bp, url_prefix='/api')
    
    return app
