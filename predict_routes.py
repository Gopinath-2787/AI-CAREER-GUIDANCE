from flask import Blueprint, request, jsonify

# ✅ CREATE BLUEPRINT FIRST
predict_bp = Blueprint("predict", __name__)

from services.prediction_service import predict_career
from services.career_service import get_career_details, calculate_skill_gap


@predict_bp.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()

        if not data:
            return jsonify({"error": "No input data"}), 400

        career, confidence = predict_career(data)
        details = get_career_details(career)

        skill_gap = calculate_skill_gap(
            details["required_skills"],
            data.get("skills", [])
        )

        return jsonify({
            "status": "success",
            "career": career,
            "career_details": details,
            "skill_gap": skill_gap
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500
