from flask import Flask
from .routes.summarization_route import summarization_bp
from .routes.essay_writing_route import essay_writing_bp
from .routes.translation_route import translation_bp
from .routes.study_guides_route import study_guides_bp
from flask_cors import CORS

  

def create_app():
    app = Flask(__name__)
    CORS(app)
    app.register_blueprint(summarization_bp)
    app.register_blueprint(essay_writing_bp)
    app.register_blueprint(translation_bp)
    app.register_blueprint(study_guides_bp)
    return app