from flask import Blueprint, jsonify
import pandas as pd
import os

career_bp = Blueprint("careers", __name__)

# ⭐ Safe path handling
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
file_path = os.path.join(BASE_DIR, "dataset", "career_data.csv")

# ⭐ Load dataset with debugging
try:
    print("📂 Loading dataset from:", file_path)

    data = pd.read_csv(file_path)

    print("✅ Dataset loaded successfully")
    print("📊 Columns found:", list(data.columns))
    print("📈 Total rows:", len(data))
    print("Available careers:", data["Career_Name"].unique()[:10])


except Exception as e:
    print("❌ Dataset loading error:", e)
    data = pd.DataFrame()


@career_bp.route("/careers", methods=["GET"])
def get_all_careers():

    # ⭐ Check dataset loaded
    if data.empty:
        return jsonify({"error": "Dataset not loaded"}), 500

    # ⭐ Column validation
    if "Career_Name" not in data.columns:
        return jsonify({
            "error": "Career Name column missing",
            "available_columns": list(data.columns)
        }), 500

    careers = data["Career_Name"].dropna().unique().tolist()

    return jsonify({
        "total_careers": len(careers),
        "careers": careers
    })
