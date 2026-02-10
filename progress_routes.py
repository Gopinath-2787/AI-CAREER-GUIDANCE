from flask import Blueprint, request, jsonify
from services.progress_service import update_progress, get_progress

progress_bp = Blueprint("progress", __name__)


# ⭐ Mark Step Completed
@progress_bp.route("/progress/update", methods=["POST"])
def update():

    data = request.json

    user_id = data["user_id"]
    career = data["career"]
    step = data["step"]

    completed = update_progress(user_id, career, step)

    return jsonify({
        "message": "Progress updated",
        "completed_steps": completed
    })


# ⭐ Get Progress
@progress_bp.route("/progress/<user_id>/<career>", methods=["GET"])
def progress(user_id, career):

    progress_data = get_progress(user_id, career)

    return jsonify(progress_data)
