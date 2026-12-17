
def recommend_jobs(user_skills, jobs):
    recommendations = []

    user_skills = {
        skill.strip().lower()
        for skill in user_skills
        if skill.strip()
    }

    for job in jobs:
        required_skills = {
            skill.strip().lower()
            for skill in (job.required_skills or "").split(",")
            if skill.strip()
        }

        if not required_skills:
            continue

        matched_skills = user_skills.intersection(required_skills)
        match_percentage = round(
            (len(matched_skills) / len(required_skills)) * 100
        )

        recommendations.append({
            "job": job,
            "matched_skills": sorted(matched_skills),
            "missing_skills": sorted(required_skills - user_skills),
            "match_percentage": match_percentage
        })

    recommendations.sort(
        key=lambda item: item["match_percentage"],
        reverse=True
    )

    return recommendations
