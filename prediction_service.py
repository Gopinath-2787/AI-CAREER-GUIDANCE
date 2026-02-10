import joblib
import numpy as np

# ==========================
# Load trained artifacts
# ==========================
model = joblib.load("model/career_model.pkl")
vectorizer = joblib.load("model/vectorizer.pkl")


# ==========================
# Prepare Input (MAIN FIX)
# ==========================
def prepare_input(data):
    """
    Converts JSON input into ML-ready vector
    """

    # Safely extract fields
    skills = " ".join(data.get("skills", []))
    branch = data.get("branch", "")
    gpa = data.get("gpa", "")
    interest = data.get("interest", "")

    # Combine exactly like training
    combined_text = f"{skills} {branch} {gpa} {interest}"

    # Vectorize
    X = vectorizer.transform([combined_text])

    return X


# ==========================
# Manual Input Prediction
# ==========================
def predict_career(data):
    X = prepare_input(data)

    career = model.predict(X)[0]

    if hasattr(model, "predict_proba"):
        confidence = float(np.max(model.predict_proba(X))) * 100
        confidence = round(confidence, 2)
    else:
        confidence = 75.0

    return career, confidence


# ==========================
# Resume Based Prediction
# ==========================
def predict_from_resume(text, branch="CSE", gpa="8.0"):
    combined = f"{text} {branch} {gpa}"
    transformed = vectorizer.transform([combined])

    return model.predict(transformed)[0]


# ==========================
# Top Career Suggestions
# ==========================
def predict_top_careers(data, top_n=3):

    X = prepare_input(data)

    probabilities = model.predict_proba(X)[0]
    classes = model.classes_

    top_indices = np.argsort(probabilities)[-top_n:][::-1]

    results = []
    for i in top_indices:
        results.append({
            "career": classes[i],
            "confidence": round(float(probabilities[i]) * 100, 2)
        })

    return results
