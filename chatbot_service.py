import requests

from services.prediction_service import predict_career
from services.skill_gap_service import find_skill_gap
from services.roadmap_service import generate_roadmap
from services.resume_parser_service import parse_resume
from services.chat_memory_service import save_message, get_chat_history


# -------------------------------------------------
# ⭐ Mentor Personality Prompt
# -------------------------------------------------
SYSTEM_PROMPT = """
You are an AI Career Mentor for college students.

Your personality:
- Friendly, supportive, and interactive
- Emotionally intelligent
- Motivating and confidence building
- Gives practical career advice

Responsibilities:
1. Highlight student strengths first
2. Give clear improvement steps
3. Adjust tone based on student emotions
4. Provide realistic industry advice
5. Encourage and inspire students
6. Ask one helpful follow-up question

Structure responses like:

⭐ Strengths
📈 Areas To Improve
🛠 Suggested Action Plan
🚀 Motivation
❓ Follow Up Question
"""


# -------------------------------------------------
# ⭐ Ollama AI Call Function
# -------------------------------------------------
def get_ai_response(prompt):

    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3",
                "prompt": prompt,
                "stream": False
            }
        )

        return response.json()["response"]

    except Exception as e:
        return f"AI Error: {str(e)}"


# -------------------------------------------------
# ⭐ Emotion Detection (Local AI)
# -------------------------------------------------
def detect_student_emotion(message):

    emotion_prompt = f"""
    Analyze the emotional tone of this student message.

    Message:
    {message}

    Classify into ONE category only:
    confident
    confused
    stressed
    neutral

    Return only the category name.
    """

    return get_ai_response(emotion_prompt).strip().lower()


# -------------------------------------------------
# ⭐ Main Chatbot With Memory
# -------------------------------------------------
def chatbot_response(user_id, student_data, user_message):

    # ✅ Save user message
    save_message(user_id, "user", user_message)

    # ✅ Detect Emotion
    student_emotion = detect_student_emotion(user_message)

    # ✅ Get chat history
    history = get_chat_history(user_id)

    # ✅ Call ML services
    career = predict_career(student_data)
    skill_gap = get_skill_gap(student_data, career)
    roadmap = generate_roadmap(career)

    # ✅ Convert history into text format
    history_text = ""
    for msg in history:
        history_text += f"{msg['role']}: {msg['content']}\n"

    # ✅ Build AI Context
    prompt = f"""
{SYSTEM_PROMPT}

Conversation History:
{history_text}

Student Profile:
{student_data}

Predicted Career:
{career}

Skill Gap:
{skill_gap}

Skill Gap Count:
{len(skill_gap)}

Detected Student Emotion:
{student_emotion}

Career Roadmap:
{roadmap}

Guidelines:
- If emotion is confused → explain clearly and simplify
- If emotion is stressed → encourage and reduce pressure
- If emotion is confident → give advanced career preparation
- If emotion is neutral → give balanced guidance

If skill gap count is high → provide beginner friendly steps
If skill gap count is low → provide advanced industry preparation

Student Question:
{user_message}
"""

    # ✅ Get AI reply from Ollama
    reply = get_ai_response(prompt)

    # ✅ Save bot reply
    save_message(user_id, "assistant", reply)

    return reply


# -------------------------------------------------
# ⭐ Resume Based Chatbot
# -------------------------------------------------
def chatbot_with_resume(user_id, resume_path, user_message):

    resume_data = parse_resume(resume_path)

    student_data = {
        "skills": resume_data.get("skills", []),
        "education": resume_data.get("education", []),
        "experience": resume_data.get("experience", [])
    }

    return chatbot_response(user_id, student_data, user_message)
