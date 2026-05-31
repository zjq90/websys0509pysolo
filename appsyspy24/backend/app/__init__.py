from flask import Flask
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
import os

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(
        os.path.abspath(os.path.dirname(__file__)), 'mortgage.db'
    )
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['JSON_AS_ASCII'] = False

    CORS(app)
    db.init_app(app)

    from app.api.loan import loan_bp
    from app.api.scheme import scheme_bp
    from app.api.repayment import repayment_bp
    from app.api.lpr import lpr_bp
    from app.api.tax import tax_bp

    app.register_blueprint(loan_bp, url_prefix='/api/loan')
    app.register_blueprint(scheme_bp, url_prefix='/api/scheme')
    app.register_blueprint(repayment_bp, url_prefix='/api/repayment')
    app.register_blueprint(lpr_bp, url_prefix='/api/lpr')
    app.register_blueprint(tax_bp, url_prefix='/api/tax')

    with app.app_context():
        db.create_all()
        from app.utils.init_lpr import init_lpr_data
        init_lpr_data()

    return app
