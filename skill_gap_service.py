def find_skill_gap(user_skills, required_skills):
    missing_skills = list(set(required_skills) - set(user_skills))
    return missing_skills
