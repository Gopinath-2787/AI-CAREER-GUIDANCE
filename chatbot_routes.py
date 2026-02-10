from flask import Blueprint, request, jsonify

from services.chatbot_service import chatbot_with_resume

chatbot_bp = Blueprint("chatbot", __name__)

@chatbot_bp.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    message = data.get("message", "").strip()

    if not message:
        return jsonify({"reply": "Please type something."})

    # 🔥 Chat-only (no resume)
    reply = chatbot_with_resume(
        user_id="web_user",
        resume_path=None,
        message=message
    )

    return jsonify({"reply": reply})
