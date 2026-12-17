
from extensions import db

class Job(db.Model):
    __tablename__ = "jobs"

    id = db.Column(db.Integer, primary_key=True)
    job_title = db.Column(db.String(150), nullable=False)
    company_name = db.Column(db.String(150), nullable=False)
    location = db.Column(db.String(150))
    job_type = db.Column(db.String(100))
    required_skills = db.Column(db.Text)
    description = db.Column(db.Text)
    experience_level = db.Column(db.String(100))
    salary = db.Column(db.String(100))
