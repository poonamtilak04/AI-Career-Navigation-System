
from datetime import datetime, timezone
from extensions import db


class Progress(db.Model):
    __tablename__ = "roadmap_progress"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    job_id = db.Column(
        db.Integer,
        db.ForeignKey("jobs.id"),
        nullable=False
    )

    started_at = db.Column(
        db.DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )

    completed_at = db.Column(db.DateTime(timezone=True))

    status = db.Column(
        db.String(50),
        default="In Progress",
        nullable=False
    )

    total_steps = db.Column(db.Integer, default=0)

    completed_steps = db.Column(db.Integer, default=0)

    job = db.relationship("Job")

    __table_args__ = (
        db.UniqueConstraint(
            "user_id",
            "job_id",
            name="unique_user_job_roadmap"
        ),
    )


class RoadmapStepProgress(db.Model):
    __tablename__ = "roadmap_step_progress"

    id = db.Column(db.Integer, primary_key=True)

    progress_id = db.Column(
        db.Integer,
        db.ForeignKey("roadmap_progress.id"),
        nullable=False
    )

    step_number = db.Column(db.Integer, nullable=False)

    skill = db.Column(db.String(150), nullable=False)

    status = db.Column(
        db.String(50),
        default="Pending",
        nullable=False
    )

    completed_at = db.Column(db.DateTime(timezone=True))
