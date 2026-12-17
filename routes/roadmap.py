
from flask import Blueprint, render_template, session, request, redirect, url_for
from extensions import db
from models.resume import Resume
from models.job import Job
from models.progress import Progress, RoadmapStepProgress
from services.resume_analyzer import analyze_resume
from services.skill_analyzer import analyze_skill_gap
from services.roadmap_generator import generate_roadmap
from services.access_control import require_completed_setup
from datetime import datetime, timezone

roadmap_bp = Blueprint("roadmap", __name__)


@roadmap_bp.route("/roadmap/<int:job_id>", methods=["GET", "POST"])
@require_completed_setup
def career_roadmap(job_id):

    job = Job.query.get_or_404(job_id)

    resume = Resume.query.filter_by(
        user_id=session["user_id"]
    ).order_by(Resume.uploaded_at.desc()).first()

    user_skills = []

    if resume and resume.extracted_text:
        analysis = analyze_resume(resume.extracted_text)
        user_skills = analysis["skills"]

    gap_analysis = analyze_skill_gap(user_skills, job)

    roadmap = generate_roadmap(
        gap_analysis["missing_skills"]
    )

    progress = Progress.query.filter_by(
        user_id=session["user_id"],
        job_id=job.id
    ).first()

    # Start learning when the user clicks the button
    if request.method == "POST" and roadmap:

        if not progress:

            progress = Progress(
                user_id=session["user_id"],
                job_id=job.id,
                total_steps=len(roadmap),
                completed_steps=0,
                status="In Progress"
            )

            db.session.add(progress)
            db.session.flush()

            for item in roadmap:
                step_progress = RoadmapStepProgress(
                    progress_id=progress.id,
                    step_number=item["step"],
                    skill=item["skill"],
                    status="Pending"
                )

                db.session.add(step_progress)

            db.session.commit()

        return redirect(
            url_for("roadmap.career_roadmap", job_id=job.id)
        )

    # Display saved progress
    if progress:
        saved_steps = RoadmapStepProgress.query.filter_by(
            progress_id=progress.id
        ).all()

        step_statuses = {
            step.step_number: step.status
            for step in saved_steps
        }

        for item in roadmap:
            item["status"] = step_statuses.get(
                item["step"], "Pending"
            )

    return render_template(
        "roadmap.html",
        job=job,
        roadmap=roadmap,
        progress=progress
    )


@roadmap_bp.route(
    "/roadmap/<int:job_id>/complete/<int:step_number>",
    methods=["POST"]
)
@require_completed_setup
def complete_roadmap_step(job_id, step_number):

    progress = Progress.query.filter_by(
        user_id=session["user_id"],
        job_id=job_id
    ).first_or_404()

    step = RoadmapStepProgress.query.filter_by(
        progress_id=progress.id,
        step_number=step_number
    ).first_or_404()

    if step.status != "Completed":
        step.status = "Completed"
        step.completed_at = datetime.now(timezone.utc)

        progress.completed_steps = RoadmapStepProgress.query.filter_by(
            progress_id=progress.id,
            status="Completed"
        ).count()

        if progress.completed_steps >= progress.total_steps:
            progress.status = "Completed"
            progress.completed_at = datetime.now(timezone.utc)

        db.session.commit()

    return redirect(
        url_for("roadmap.career_roadmap", job_id=job_id)
    )
