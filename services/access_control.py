
from functools import wraps

from flask import session, redirect, url_for, flash

from models.profile import Profile
from models.education import Education
from models.resume import Resume


def check_profile_completion(user_id):

    profile = Profile.query.filter_by(
        user_id=user_id
    ).first()

    if not profile:
        return "profile"

    personal_fields = [
        profile.full_name,
        profile.phone,
        profile.location,
        profile.career_status,
        profile.career_interest,
        profile.target_role,
        profile.experience_level
    ]

    if any(not value or not str(value).strip() for value in personal_fields):
        return "profile"

    education = Education.query.filter_by(
        profile_id=profile.id
    ).first()

    if not education:
        return "profile"

    education_fields = [
        education.degree,
        education.specialization,
        education.college,
        education.graduation_year,
        education.percentage
    ]

    if any(value is None or not str(value).strip() for value in education_fields):
        return "profile"

    resume = Resume.query.filter_by(
        user_id=user_id
    ).order_by(Resume.uploaded_at.desc()).first()

    if not resume or not resume.extracted_text or not resume.extracted_text.strip():
        return "resume"

    return "complete"


def require_completed_setup(view_function):

    @wraps(view_function)
    def decorated_function(*args, **kwargs):

        if "user_id" not in session:
            return redirect(url_for("auth.login"))

        completion = check_profile_completion(
            session["user_id"]
        )

        if completion == "profile":
            flash("Please complete your personal and education details first.")
            return redirect(url_for("profile.profile_page"))

        if completion == "resume":
            flash("Please upload your resume to unlock the dashboard.")
            return redirect(url_for("resume.resume_page"))

        return view_function(*args, **kwargs)

    return decorated_function
