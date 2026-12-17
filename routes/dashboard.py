

from services.access_control import require_completed_setup
from flask import Blueprint, render_template, session, redirect, url_for

from models.application import Application
from models.resume import Resume
from models.job import Job
from models.progress import Progress
from services.resume_analyzer import analyze_resume

dashboard_bp = Blueprint("dashboard", __name__)


@dashboard_bp.route("/dashboard")
@require_completed_setup
def dashboard():

    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    user_id = session["user_id"]

    # Application Statistics
    applications = Application.query.filter_by(
        user_id=user_id
    ).all()

    total_applications = len(applications)

    under_review = sum(
        1 for app in applications if app.status == "Under Review"
    )

    interviews = sum(
        1 for app in applications if app.status == "Interview"
    )

    selected = sum(
        1 for app in applications if app.status == "Selected"
    )

    applied = sum(
        1 for app in applications if app.status == "Applied"
    )

    rejected = sum(
        1 for app in applications if app.status == "Rejected"
    )

    recent_applications = sorted(
        applications,
        key=lambda app: app.application_date,
        reverse=True
    )[:5]

    # Resume Statistics
    resume = Resume.query.filter_by(
        user_id=user_id
    ).order_by(Resume.uploaded_at.desc()).first()

    resume_score = 0

    if resume and resume.extracted_text:
        analysis = analyze_resume(resume.extracted_text)
        resume_score = analysis["score"]

    # Job Statistics
    total_jobs = Job.query.count()

    # Learning Roadmap Statistics
    roadmaps = Progress.query.filter_by(
        user_id=user_id
    ).all()

    total_roadmaps = len(roadmaps)

    completed_roadmaps = sum(
        1 for roadmap in roadmaps
        if roadmap.status == "Completed"
    )

    total_learning_steps = sum(
        roadmap.total_steps for roadmap in roadmaps
    )

    completed_learning_steps = sum(
        roadmap.completed_steps for roadmap in roadmaps
    )

    learning_progress = 0

    if total_learning_steps > 0:
        learning_progress = round(
            (completed_learning_steps / total_learning_steps) * 100
        )

    return render_template(
        "dashboard.html",
        username=session.get("username"),
        total_applications=total_applications,
        under_review=under_review,
        interviews=interviews,
        selected=selected,
        resume_score=resume_score,
        total_jobs=total_jobs,
        applied=applied,
        rejected=rejected,
        recent_applications=recent_applications,
        total_roadmaps=total_roadmaps,
        completed_roadmaps=completed_roadmaps,
        total_learning_steps=total_learning_steps,
        completed_learning_steps=completed_learning_steps,
        learning_progress=learning_progress
    )
