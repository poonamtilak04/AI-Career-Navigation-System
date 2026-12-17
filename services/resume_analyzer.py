
import re


TECHNICAL_SKILLS = [
    "Python", "Java", "C", "C++", "JavaScript",
    "HTML", "CSS", "SQL", "PostgreSQL", "MySQL",
    "Flask", "Django", "React", "Node.js",
    "Machine Learning", "Artificial Intelligence",
    "Data Science", "Data Analysis",
    "Excel", "Power BI", "Tableau",
    "Git", "GitHub", "AWS", "Cloud Computing",
    "Communication", "Problem Solving",
    "Teamwork", "Leadership", "Time Management"
]

RECOMMENDED_SKILLS = [
    "Python", "SQL", "Communication", "Problem Solving",
    "Git", "Data Analysis", "Machine Learning", "Teamwork"
]


def analyze_resume(resume_text):

    text = resume_text.lower()

    # Detect skills
    found_skills = []

    for skill in TECHNICAL_SKILLS:
        pattern = r"(?<!\w)" + re.escape(skill.lower()) + r"(?!\w)"

        if re.search(pattern, text):
            found_skills.append(skill)

    # Find missing recommended skills
    missing_skills = [
        skill for skill in RECOMMENDED_SKILLS
        if skill not in found_skills
    ]

    # Calculate resume score
    total_skills = len(found_skills)

    if total_skills >= 10:
        score = 90
    elif total_skills >= 7:
        score = 80
    elif total_skills >= 5:
        score = 70
    elif total_skills >= 3:
        score = 60
    else:
        score = 40

    # Detect experience
    experience_match = re.search(
        r"(\d+(?:\.\d+)?)\+?\s*(?:years?|yrs?)",
        text
    )

    if experience_match:
        experience = experience_match.group(1) + " years"
    elif "fresher" in text:
        experience = "Fresher"
    else:
        experience = "Not detected"

    # Detect education
    education_levels = [
        "ph.d", "phd", "doctorate",
        "m.tech", "m.e.", "mba", "m.sc", "m.com", "m.a.",
        "b.tech", "b.e.", "b.sc", "b.com", "b.a.",
        "bca", "mca", "diploma", "bachelor", "master"
    ]

    education = "Not detected"

    for level in education_levels:
        if level in text:
            education = level.upper()
            break

    # Detect certification-related lines
    certification_lines = set()

    for line in resume_text.splitlines():
        if re.search(
            r"\b(certification|certificate|certified)\b",
            line,
            re.IGNORECASE
        ):
            cleaned_line = line.strip()

            if cleaned_line:
                certification_lines.add(cleaned_line)

    certifications = len(certification_lines)

    # Improvement suggestions
    suggestions = []

    if "Python" not in found_skills:
        suggestions.append("Consider learning Python programming.")

    if "SQL" not in found_skills:
        suggestions.append("Add SQL and database knowledge to your skill set.")

    if "Git" not in found_skills:
        suggestions.append("Learn Git and GitHub for version control.")

    if "Communication" not in found_skills:
        suggestions.append("Highlight your communication skills.")

    if "Problem Solving" not in found_skills:
        suggestions.append("Include examples of your problem-solving abilities.")

    if not suggestions:
        suggestions.append(
            "Keep updating your resume with new skills and projects."
        )

    return {
        "score": score,
        "skills": found_skills,
        "total_skills": total_skills,
        "missing_skills": missing_skills,
        "suggestions": suggestions,
        "experience": experience,
        "education": education,
        "certifications": certifications
    }


