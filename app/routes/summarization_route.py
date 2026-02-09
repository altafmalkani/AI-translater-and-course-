from flask import Blueprint, request, jsonify
from app.services.summarization import summarizer

summarization_bp = Blueprint("summarization", __name__)

@summarization_bp.route("/summarize", methods=["POST"])
def summarize():
    data = request.get_json()

    content = data.get("content")

    summarized_text = summarizer(content)

    return jsonify({
        "original_content": content,
        "summarized_text": summarized_text
    })

