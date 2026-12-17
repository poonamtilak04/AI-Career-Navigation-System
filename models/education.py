
from extensions import db


class Education(db.Model):
    __tablename__ = "education"

    id = db.Column(db.Integer, primary_key=True)

    profile_id = db.Column(
        db.Integer,
        db.ForeignKey("profiles.id"),
        nullable=False
    )

    degree = db.Column(db.String(120))
    specialization = db.Column(db.String(120))
    college = db.Column(db.String(200))
    graduation_year = db.Column(db.Integer)
    percentage = db.Column(db.Float)

    profile = db.relationship(
        "Profile",
        backref=db.backref(
            "education",
            cascade="all, delete-orphan"
        )
    )
