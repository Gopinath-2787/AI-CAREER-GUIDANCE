from services.career_service import get_career_details


# ⭐ Manual Roadmap Backup (Static Roadmaps + Extra Info)
roadmaps = {
    "Data Scientist": {
        "steps": [
            "Learn Python",
            "Learn Statistics",
            "Learn Machine Learning",
            "Build Projects"
        ],
        "estimated_time": "6-8 months",
        "difficulty_level": "High",
        "recommended_courses": [
            "Machine Learning by Andrew Ng (Coursera)",
            "Python for Data Science (Coursera)",
            "Data Science Career Track (freeCodeCamp)"
        ]
    },

    "Web Developer": {
        "steps": [
            "Learn HTML & CSS",
            "Learn JavaScript",
            "Learn React",
            "Build Websites"
        ],
        "estimated_time": "4-6 months",
        "difficulty_level": "Medium",
        "recommended_courses": [
            "Full Stack Web Development (Udemy)",
            "Responsive Web Design (freeCodeCamp)",
            "React Course (Scrimba)"
        ]
    },

    "AI Engineer": {
        "steps": [
            "Learn Python",
            "Learn Machine Learning",
            "Learn Deep Learning",
            "Build AI Projects"
        ],
        "estimated_time": "8-12 months",
        "difficulty_level": "Very High",
        "recommended_courses": [
            "Deep Learning Specialization (Coursera)",
            "AI Engineer Path (Udacity)",
            "PyTorch for Deep Learning"
        ]
    }
}


# ⭐ Helper Function — Convert Dataset Roadmap Text To List
def split_steps(text):
    if isinstance(text, str):
        return [step.strip() for step in text.split(",")]
    return []


# ⭐ Main Roadmap Generator
def generate_roadmap(career_name):

    # 1️⃣ Check Static Dictionary First
    if career_name in roadmaps:
        return {
            "career": career_name,
            "roadmap_source": "static",
            "steps": roadmaps[career_name]["steps"],
            "estimated_time": roadmaps[career_name]["estimated_time"],
            "difficulty_level": roadmaps[career_name]["difficulty_level"],
            "recommended_courses": roadmaps[career_name]["recommended_courses"]
        }

    # 2️⃣ Otherwise Fetch From Dataset
    try:
        career = get_career_details(career_name)

        return {
            "career": career_name,
            "roadmap_source": "dataset",

            "beginner": split_steps(career["beginner_roadmap"]),
            "intermediate": split_steps(career["intermediate_roadmap"]),
            "advanced": split_steps(career["advanced_roadmap"]),

            # ⭐ Default Extra Info (For Dataset Careers)
            "estimated_time": "6-12 months (varies based on learning pace)",
            "difficulty_level": "Moderate to High",
            "recommended_courses": [
                "Coursera Professional Certificate",
                "Udemy Career Development Course",
                "freeCodeCamp Learning Path"
            ]
        }

    except Exception:
        return {
            "career": career_name,
            "message": "Roadmap not available"
        }
