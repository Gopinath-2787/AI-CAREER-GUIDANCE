from flask import Flask
from flask_cors import CORS

# Import Blueprints
from routes.predict_routes import predict_bp
from routes.health_routes import health_bp
from routes.career_routes import career_bp
from routes.resume_routes import resume_bp
from routes.progress_routes import progress_bp
from routes.roadmap_routes import roadmap_bp
from routes.chatbot_routes import chatbot_bp

app = Flask(__name__)
app.secret_key = "career-guidance-secret"  # 🔥 REQUIRED for chatbot session
CORS(app)

# Register Blueprints
app.register_blueprint(predict_bp)
app.register_blueprint(career_bp)
app.register_blueprint(resume_bp)
app.register_blueprint(progress_bp)
app.register_blueprint(roadmap_bp)
app.register_blueprint(health_bp)
app.register_blueprint(chatbot_bp, url_prefix="/chatbot")

@app.route("/")
def home():
    return {"message": "Career Guidance Backend Running"}

if __name__ == "__main__":
    print(app.url_map)
    app.run(debug=True)
