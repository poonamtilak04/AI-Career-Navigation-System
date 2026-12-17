
from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from extensions import db
from models.profile import Profile
from models.education import Education

profile_bp = Blueprint("profile", __name__)


@profile_bp.route("/profile", methods=["GET", "POST"])
def profile_page():

    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    profile = Profile.query.filter_by(
        user_id=session["user_id"]
    ).first()

    education = None

    if profile:
        education = Education.query.filter_by(
            profile_id=profile.id
        ).first()

    if request.method == "POST":

        if profile is None:
            profile = Profile(user_id=session["user_id"])
            db.session.add(profile)
            db.session.flush()

        if education is None:
            education = Education(profile_id=profile.id)
            db.session.add(education)

        # Personal information
        profile.full_name = request.form.get("full_name")
        profile.phone = request.form.get("phone")
        profile.location = request.form.get("location")

        # Career preferences
        profile.career_status = request.form.get("career_status")
        profile.career_interest = request.form.get("career_interest")
        profile.target_role = request.form.get("target_role")
        profile.experience_level = request.form.get("experience_level")

        # Education details
        education.degree = request.form.get("degree")
        education.specialization = request.form.get("specialization")
        education.college = request.form.get("college")

        graduation_date = request.form.get("graduation_date")

        if graduation_date:
            education.graduation_year = int(graduation_date[:4])
        else:
            education.graduation_year = None

        percentage = request.form.get("percentage")
        education.percentage = float(percentage) if percentage else None

        db.session.commit()

        flash("Your profile has been updated successfully!")
        return redirect(url_for("profile.profile_page"))

    return render_template(
        "profile.html",
        profile=profile,
        education=education,
        username=session.get("username")
    )

