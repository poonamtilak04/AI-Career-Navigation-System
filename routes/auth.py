
from flask import Blueprint, render_template, request, redirect, url_for, flash, session, current_app
from datetime import timedelta
from werkzeug.security import generate_password_hash, check_password_hash

from extensions import db
from models.user import User

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        if not username or not email or not password:
            flash("Please fill in all fields.")
            return redirect(url_for("auth.register"))

        if "@" not in email or "." not in email.split("@")[-1]:
            flash("Please enter a valid email address.")
            return redirect(url_for("auth.register"))

        if User.query.filter_by(username=username).first():
            flash("Username already exists. Please choose another.")
            return redirect(url_for("auth.register"))

        if User.query.filter_by(email=email).first():
            flash("Email already registered. Please use another email.")
            return redirect(url_for("auth.register"))

        if len(password) < 8:
            flash("Password must contain at least 8 characters.")
            return redirect(url_for("auth.register"))

        hashed_password = generate_password_hash(password)

        new_user = User(
            username=username,
            email=email,
            password_hash=hashed_password
        )

        db.session.add(new_user)
        db.session.commit()

        flash("Registration successful! Please log in.")
        return redirect(url_for("auth.login"))

    return render_template("register.html")


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        identifier = (
            request.form.get("identifier")
            or request.form.get("username")
            or request.form.get("email")
            or ""
        ).strip()

        password = request.form.get("password", "")

        user = User.query.filter_by(email=identifier.lower()).first()

        # Support existing accounts that use a username.
        if not user:
            user = User.query.filter_by(username=identifier).first()

        if user and check_password_hash(user.password_hash, password):
            session["user_id"] = user.id
            session["username"] = user.username
            session.permanent = request.form.get("remember_me") == "yes"
            return redirect(url_for("profile.profile_page"))

        flash("Invalid email/username or password.")

    return render_template("login.html")


@auth_bp.route("/logout")
def logout():
    session.clear()
    flash("You have logged out successfully.")
    return redirect(url_for("auth.login"))


@auth_bp.route("/forgot-password", methods=["GET", "POST"])
def forgot_password():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip().lower()

        user = User.query.filter_by(
            username=username,
            email=email
        ).first()

        if not user:
            flash("Username or email does not match our records.")
            return redirect(url_for("auth.forgot_password"))

        session["password_reset_user_id"] = user.id

        return redirect(url_for("auth.reset_password"))

    return render_template("forgot_password.html")


@auth_bp.route("/reset-password", methods=["GET", "POST"])
def reset_password():
    user_id = session.get("password_reset_user_id")

    if not user_id:
        flash("Please verify your account first.")
        return redirect(url_for("auth.forgot_password"))

    user = User.query.get(user_id)

    if not user:
        session.pop("password_reset_user_id", None)
        flash("Account not found.")
        return redirect(url_for("auth.forgot_password"))

    if request.method == "POST":
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")

        if len(password) < 8:
            flash("Password must contain at least 8 characters.")
            return redirect(url_for("auth.reset_password"))

        if password != confirm_password:
            flash("Passwords do not match.")
            return redirect(url_for("auth.reset_password"))

        user.password_hash = generate_password_hash(password)
        db.session.commit()

        session.pop("password_reset_user_id", None)

        flash("Password reset successful! Please log in.")
        return redirect(url_for("auth.login"))

    return render_template("reset_password.html")
