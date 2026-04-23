def extract_skills(repositories):

    skills = set()

    keywords = [
        "machine learning",
        "deep learning",
        "nlp",
        "data analysis",
        "flask",
        "django",
        "tensorflow",
        "pytorch",
        "docker",
        "sql",
        "mongodb"
    ]

    for repo in repositories:

        language = repo.get("language")

        if language:
            skills.add(language.lower())

        readme = repo.get("readme", "").lower()

        for word in keywords:
            if word in readme:
                skills.add(word)

    return skills


def get_role_skills(role):

    role_skills = {

        "data scientist": [
            "python",
            "machine learning",
            "statistics",
            "data analysis",
            "pandas",
            "numpy",
            "deep learning"
        ],

        "machine learning engineer": [
            "python",
            "machine learning",
            "deep learning",
            "tensorflow",
            "pytorch",
            "docker",
            "mlops"
        ],

        "backend developer": [
            "python",
            "django",
            "flask",
            "sql",
            "docker",
            "api"
        ]
    }

    return role_skills.get(role.lower(), [])


def analyze_skill_gap(repositories, role):

    detected_skills = extract_skills(repositories)

    required_skills = set(get_role_skills(role))

    missing_skills = required_skills - detected_skills

    return detected_skills, missing_skills


def learning_recommendations(missing_skills):

    suggestions = []

    for skill in missing_skills:

        suggestions.append(
            f"Learn {skill} by building a small project or completing an online tutorial."
        )

    return suggestions