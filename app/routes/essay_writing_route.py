from flask import Blueprint, request, jsonify
from app.services.essay_writing import write_essay

essay_writing_bp = Blueprint("essay_writing", __name__)

@essay_writing_bp.route("/write-essay", methods=["POST"])
def essay_write():
    data = request.get_json()

    topic = data.get("topic")
    level = data.get("level")
    length = data.get("length")

    essay = write_essay(topic, level, length)

    return jsonify({
        "topic": topic,
        "level": level,
        "length": length,
        "essay": essay
    })