
def analyze_skill_gap(user_skills, job):
    user_skills = {
        skill.strip().lower()
        for skill in user_skills
        if skill.strip()
    }

    required_skills = {
        skill.strip().lower()
        for skill in (job.required_skills or "").split(",")
        if skill.strip()
    }

    matched_skills = user_skills.intersection(required_skills)
    missing_skills = required_skills - user_skills

    if required_skills:
        match_percentage = round(
            (len(matched_skills) / len(required_skills)) * 100
        )
    else:
        match_percentage = 0

    return {
        "matched_skills": sorted(matched_skills),
        "missing_skills": sorted(missing_skills),
        "total_required": len(required_skills),
        "total_matched": len(matched_skills),
        "match_percentage": match_percentage
    }
