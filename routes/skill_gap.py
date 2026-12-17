
from flask import Blueprint, render_template, session
from models.job import Job
from models.resume import Resume
from services.resume_analyzer import analyze_resume
from services.skill_analyzer import analyze_skill_gap
from services.access_control import require_completed_setup

skill_gap_bp = Blueprint("skill_gap", __name__)


@skill_gap_bp.route("/skill-gap/<int:job_id>")
@require_completed_setup
def skill_gap_analysis(job_id):

    job = Job.query.get_or_404(job_id)

    resume = Resume.query.filter_by(
        user_id=session["user_id"]
    ).order_by(Resume.uploaded_at.desc()).first()

    user_skills = []

    if resume and resume.extracted_text:
        analysis = analyze_resume(resume.extracted_text)
        user_skills = analysis["skills"]

    gap_analysis = analyze_skill_gap(user_skills, job)

    return render_template(
        "skill_gap.html",
        job=job,
        gap_analysis=gap_analysis
    )

