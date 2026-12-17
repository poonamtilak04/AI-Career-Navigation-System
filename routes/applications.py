
from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from extensions import db
from models.application import Application
from models.job import Job
from services.access_control import require_completed_setup

applications_bp = Blueprint("applications", __name__)


@applications_bp.route("/applications")
@require_completed_setup
def application_list():

    applications = Application.query.filter_by(
        user_id=session["user_id"]
    ).order_by(Application.application_date.desc()).all()

    return render_template(
        "applications.html",
        applications=applications
    )


@applications_bp.route("/applications/add/<int:job_id>", methods=["POST"])
@require_completed_setup
def add_application(job_id):

    job = Job.query.get_or_404(job_id)

    existing_application = Application.query.filter_by(
        user_id=session["user_id"],
        job_id=job.id
    ).first()

    if existing_application:
        flash("You have already applied for this job.")
    else:
        application = Application(
            user_id=session["user_id"],
            job_id=job.id,
            status="Applied"
        )

        db.session.add(application)
        db.session.commit()

        flash("Job application added successfully!")

    return redirect(url_for("applications.application_list"))


@applications_bp.route("/applications/update/<int:application_id>", methods=["POST"])
@require_completed_setup
def update_application(application_id):

    application = Application.query.filter_by(
        id=application_id,
        user_id=session["user_id"]
    ).first_or_404()

    allowed_statuses = [
        "Applied",
        "Under Review",
        "Interview",
        "Selected",
        "Rejected"
    ]

    new_status = request.form.get("status")

    if new_status in allowed_statuses:
        application.status = new_status
        db.session.commit()
        flash("Application status updated successfully!")
    else:
        flash("Invalid application status.")

    return redirect(url_for("applications.application_list"))

