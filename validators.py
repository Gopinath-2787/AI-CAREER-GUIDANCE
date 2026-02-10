def validate_input(data):
    # Required fields
    required_fields = ["skills", "branch", "gpa"]

    # Check presence
    for field in required_fields:
        if field not in data:
            return False

    # Validate skills
    if not isinstance(data["skills"], list):
        return False
    if len(data["skills"]) == 0:
        return False

    # Validate branch
    if not isinstance(data["branch"], str):
        return False
    if not data["branch"].strip():
        return False

    # Validate GPA
    if not isinstance(data["gpa"], str):
        return False
    if not data["gpa"].strip():
        return False

    # interest is OPTIONAL (good design)
    return True
