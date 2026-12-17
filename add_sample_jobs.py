from app import app
from extensions import db
from models.job import Job

sample_jobs = [
    Job(
        job_title="Python Developer",
        company_name="Tech Solutions",
        location="Pune",
        job_type="Full Time",
        required_skills="Python, SQL, Flask, Git",
        description="Develop and maintain Python-based web applications.",
        experience_level="Fresher",
        salary="3-5 LPA"
    ),
    Job(
        job_title="Data Analyst",
        company_name="Data Insights",
        location="Mumbai",
        job_type="Full Time",
        required_skills="Python, SQL, Excel, Data Analysis",
        description="Analyze datasets and prepare business reports.",
        experience_level="Entry Level",
        salary="3-6 LPA"
    ),
    Job(
        job_title="Web Developer",
        company_name="Creative Web Technologies",
        location="Bangalore",
        job_type="Full Time",
        required_skills="HTML, CSS, JavaScript, Python",
        description="Build and maintain responsive websites.",
        experience_level="Fresher",
        salary="2.5-4 LPA"
    ),
    Job(
        job_title="Machine Learning Intern",
        company_name="AI Innovations",
        location="Remote",
        job_type="Internship",
        required_skills="Python, Machine Learning, SQL",
        description="Assist in developing and testing machine learning models.",
        experience_level="Fresher",
        salary="15,000-25,000 per month"
    ),
    Job(
        job_title="Junior Software Developer",
        company_name="Digital Systems",
        location="Pune",
        job_type="Full Time",
        required_skills="Java, SQL, Git, Problem Solving",
        description="Work with the development team to build software solutions.",
        experience_level="Entry Level",
        salary="3-5 LPA"
    )
]

with app.app_context():
    existing_jobs = Job.query.count()

    if existing_jobs == 0:
        db.session.add_all(sample_jobs)
        db.session.commit()
        print("Sample jobs added successfully!")
    else:
        print("Jobs already exist. No duplicate records added.")
