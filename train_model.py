import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
import joblib

# Load dataset (IMPORTANT FIX)
data = pd.read_csv("../dataset/career_data.csv")

# Combine features
data["combined_features"] = (
    data["Required_Skills"].astype(str) + " " +
    data["Suitable_Branch"].astype(str) + " " +
    data["Preferred_GPA_Range"].astype(str)
)

X_text = data["combined_features"]
y = data["Career_Name"]

# Vectorization (UPGRADED)
vectorizer = TfidfVectorizer(
    max_features=5000,
    ngram_range=(1,2),
    stop_words="english"
)

X = vectorizer.fit_transform(X_text)

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Model (TUNED)
model = RandomForestClassifier(
    n_estimators=300,
    random_state=42,
    n_jobs=-1
)

model.fit(X_train, y_train)

# Evaluation
y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)
print("Model Accuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

# Save
joblib.dump(model, "career_model.pkl")
joblib.dump(vectorizer, "vectorizer.pkl")

print("Career model trained successfully")
