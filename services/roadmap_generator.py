
def generate_roadmap(missing_skills):
    roadmap = []

    for index, skill in enumerate(missing_skills, start=1):
        roadmap.append({
            "step": index,
            "skill": skill,
            "duration": "2 Weeks",
            "activities": [
                f"Learn the basic concepts of {skill}.",
                f"Practise {skill} through exercises and examples.",
                f"Build a small project using {skill}.",
                f"Review your progress and improve your knowledge."
            ],
            "status": "Not Started"
        })

    return roadmap
