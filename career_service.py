import pandas as pd
import os

# Safe dataset path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATASET_PATH = os.path.join(BASE_DIR, "dataset", "career_data.csv")

# Load dataset
data = pd.read_csv(DATASET_PATH)


def get_career_details(career_name):
    """
    Fetch career details from dataset
    """
    row = data[
        data["Career_Name"].str.strip().str.lower()
        == career_name.strip().lower()
    ]

    if row.empty:
        return {}

    row = row.iloc[0]

    required_skills = [
        s.strip() for s in str(row["Required_Skills"]).split(",")
    ]

    return {
        "career_name": row["Career_Name"],
        "description": row["Description"],
        "required_skills": required_skills,
        "tools": row["Tools"],
        "career_outcomes": row["Career_Outcomes"]
    }


def calculate_skill_gap(required_skills, user_skills):
    """
    Compare required skills vs user skills
    """
    req = [s.lower().strip() for s in required_skills]
    user = [s.lower().strip() for s in user_skills]

    return [
        required_skills[i]
        for i in range(len(req))
        if req[i] not in user
    ]
