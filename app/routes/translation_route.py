from flask import Blueprint, request, jsonify
from app.services.translation import translate_text


translation_bp = Blueprint("translation", __name__)
@translation_bp.route("/translate", methods=["POST"])
def translate():
    try:
        data = request.json
        text = data.get("text")
        source_language = data.get("source_language")
        target_language = data.get("target_language")

        if not text or not source_language or not target_language:
            return jsonify({"error": "Missing required parameters"}), 400

        translated_text = translate_text(text, source_language, target_language)
        return jsonify({"translated_text": translated_text}), 200
    except Exception as e:
        return jsonify({"error": "An unexpected error occurred.", "details": str(e)}), 500