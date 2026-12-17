
import os
import uuid

from flask import (
    Blueprint, render_template, request,
    redirect, url_for, session, flash, current_app
)
from werkzeug.utils import secure_filename
from pypdf import PdfReader

from extensions import db
from models.resume import Resume
from services.resume_analyzer import analyze_resume

resume_bp = Blueprint("resume", __name__)


@resume_bp.route("/resume", methods=["GET"])

@resume_bp.route("/resume", methods=["GET"])
def resume_page():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    resume = Resume.query.filter_by(
        user_id=session["user_id"]
    ).order_by(Resume.uploaded_at.desc()).first()

    analysis = None

    if resume and resume.extracted_text:
        analysis = analyze_resume(resume.extracted_text)

    return render_template(
        "resume.html",
        resume=resume,
        analysis=analysis
    )


@resume_bp.route("/resume/upload", methods=["POST"])
def upload_resume():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    file = request.files.get("resume")

    if not file or file.filename == "":
        flash("Please select a PDF resume.")
        return redirect(url_for("resume.resume_page"))

    original_filename = secure_filename(file.filename)

    if not original_filename.lower().endswith(".pdf"):
        flash("Only PDF files are allowed.")
        return redirect(url_for("resume.resume_page"))

    unique_filename = f"{uuid.uuid4().hex}_{original_filename}"

    upload_folder = current_app.config["UPLOAD_FOLDER"]
    os.makedirs(upload_folder, exist_ok=True)

    file_path = os.path.join(upload_folder, unique_filename)

    try:
        file.save(file_path)

        reader = PdfReader(file_path)

        if reader.is_encrypted:
            raise ValueError("Password-protected PDFs are not supported.")

        extracted_text = "\n".join(
            page.extract_text() or "" for page in reader.pages
        )

        if not extracted_text.strip():
            raise ValueError("No readable text found in this PDF.")

        new_resume = Resume(
            user_id=session["user_id"],
            filename=unique_filename,
            extracted_text=extracted_text
        )

        db.session.add(new_resume)
        db.session.commit()

        flash("Resume uploaded successfully!")

    except Exception as error:
        db.session.rollback()

        if os.path.exists(file_path):
            os.remove(file_path)

        if isinstance(error, ValueError):
            flash(str(error))
        else:
            flash("Could not process this PDF. Please try another file.")

    return redirect(url_for("resume.resume_page"))
