from flask import Blueprint, request, jsonify
import os
from services.resume_parser_service import extract_text_from_pdf
from services.prediction_service import predict_from_resume

resume_bp = Blueprint("resume", __name__)

UPLOAD_FOLDER = "uploads"

@resume_bp.route("/upload_resume", methods=["POST"])
def upload_resume():

    if "resume" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files["resume"]

    file_path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(file_path)

    # Extract resume text
    resume_text = extract_text_from_pdf(file_path)

    # Predict career
    career = predict_from_resume(resume_text)

    return jsonify({
        "predicted_career": career
    })
