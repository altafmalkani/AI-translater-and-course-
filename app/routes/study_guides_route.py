
from flask import Blueprint, request, jsonify
from app.services.studies_guides import generate_study_guide
study_guides_bp = Blueprint("study_guides", __name__)
@study_guides_bp.route("/study-guide", methods=["POST"])
def study_guide():
    try:
        data = request.json
        topic = data.get("topic")
        subject = data.get("subject")
        grade_level = data.get("grade_level")

        if not topic or not subject or not grade_level:
            return jsonify({"error": "Missing required parameters"}), 400

        study_guide = generate_study_guide(topic, subject, grade_level)
        return jsonify({"study_guide": study_guide}), 200
    except Exception as e:
        return jsonify({"error": "An unexpected error occurred.", "details": str(e)}), 500