
from flask import Flask, session, redirect, url_for
from config import Config
from extensions import db

from routes.auth import auth_bp
from routes.profile import profile_bp
from routes.resume import resume_bp
from routes.jobs import jobs_bp
from routes.skill_gap import skill_gap_bp
from routes.roadmap import roadmap_bp
from routes.applications import applications_bp
from routes.dashboard import dashboard_bp
from services.access_control import check_profile_completion

import models

app = Flask(__name__)
import os

app.config["UPLOAD_FOLDER"] = os.path.join(
    app.root_path, "uploads", "resumes"
)

os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
app.config.from_object(Config)
from datetime import timedelta

app.config["PERMANENT_SESSION_LIFETIME"] = timedelta(days=30)

db.init_app(app)

# Register routes
app.register_blueprint(auth_bp)
app.register_blueprint(profile_bp)
app.register_blueprint(resume_bp)
app.register_blueprint(jobs_bp)
app.register_blueprint(skill_gap_bp)
app.register_blueprint(roadmap_bp)
app.register_blueprint(applications_bp)
app.register_blueprint(dashboard_bp)
@app.context_processor
def inject_setup_status():
    user_id = session.get("user_id")

    if not user_id:
        return {"setup_complete": False}

    return {
        "setup_complete": check_profile_completion(user_id) == "complete"
    }
# Create database tables
with app.app_context():
    db.create_all()
    print("Database tables created successfully!")


@app.route("/")
def home():
    return redirect(url_for("auth.login"))

if __name__ == "__main__":
    app.run(debug=True)



