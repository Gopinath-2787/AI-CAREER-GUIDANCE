from flask import Blueprint, jsonify
from services.roadmap_service import generate_roadmap

roadmap_bp = Blueprint("roadmap", __name__)


@roadmap_bp.route("/roadmap/<career_name>", methods=["GET"])
def roadmap(career_name):

    roadmap_data = generate_roadmap(career_name)

    return jsonify(roadmap_data)
