import json
import os
from services.roadmap_service import generate_roadmap

PROGRESS_FILE = "progress_data.json"


# ⭐ Load Progress Data
def load_progress():
    if not os.path.exists(PROGRESS_FILE):
        return {}

    with open(PROGRESS_FILE, "r") as f:
        return json.load(f)


# ⭐ Save Progress Data
def save_progress(data):
    with open(PROGRESS_FILE, "w") as f:
        json.dump(data, f, indent=4)


# ⭐ Update Progress
def update_progress(user_id, career, completed_step):

    data = load_progress()

    if user_id not in data:
        data[user_id] = {}

    if career not in data[user_id]:
        data[user_id][career] = []

    if completed_step not in data[user_id][career]:
        data[user_id][career].append(completed_step)

    save_progress(data)

    return data[user_id][career]


# ⭐ Get Progress
def get_progress(user_id, career):

    data = load_progress()

    completed = data.get(user_id, {}).get(career, [])

    roadmap = generate_roadmap(career)

    steps = roadmap.get("steps", [])

    total = len(steps)
    done = len(completed)

    progress_percent = (done / total * 100) if total > 0 else 0

    return {
        "completed_steps": completed,
        "total_steps": total,
        "progress_percent": round(progress_percent, 2)
    }
