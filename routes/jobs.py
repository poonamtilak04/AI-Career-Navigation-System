
from flask import Blueprint, render_template, session, redirect, url_for
from models.job import Job
from models.resume import Resume
from services.job_recommender import recommend_jobs
from services.access_control import require_completed_setup

jobs_bp = Blueprint("jobs", __name__)


@jobs_bp.route("/jobs")
@require_completed_setup
def job_recommendations():
    resume = Resume.query.filter_by(
        user_id=session["user_id"]
    ).order_by(Resume.uploaded_at.desc()).first()

    user_skills = []

    if resume and resume.extracted_text:
        from services.resume_analyzer import analyze_resume
        analysis = analyze_resume(resume.extracted_text)
        user_skills = analysis["skills"]

    jobs = Job.query.all()

    recommendations = recommend_jobs(user_skills, jobs)

    return render_template(
        "jobs.html",
        recommendations=recommendations
    )

