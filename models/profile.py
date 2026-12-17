
from extensions import db


class Profile(db.Model):
    __tablename__ = "profiles"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        unique=True,
        nullable=False
    )

    full_name = db.Column(db.String(120))
    phone = db.Column(db.String(20))
    location = db.Column(db.String(150))
    career_status = db.Column(db.String(100))
    career_interest = db.Column(db.String(150))
    target_role = db.Column(db.String(150))
    experience_level = db.Column(db.String(100))
