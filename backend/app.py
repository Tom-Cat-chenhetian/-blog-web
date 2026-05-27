from flask import Flask
from flask_cors import CORS
from backend.config import SECRET_KEY
from backend.database import init_db


def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = SECRET_KEY
    CORS(app)

    init_db()

    from backend.routes.auth_routes import auth_bp
    from backend.routes.post_routes import post_bp
    from backend.routes.comment_routes import comment_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(post_bp)
    app.register_blueprint(comment_bp)

    return app
