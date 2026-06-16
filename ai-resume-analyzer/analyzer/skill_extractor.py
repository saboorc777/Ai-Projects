import re


def extract_skills(text):

    text = text.lower()

    skills_db = [

        "python",
        "java",
        "javascript",
        "typescript",
        "react",
        "nextjs",
        "nodejs",
        "express",
        "html",
        "css",
        "tailwind",
        "bootstrap",
        "php",
        "laravel",
        "django",
        "flask",
        "fastapi",
        "mysql",
        "mongodb",
        "postgresql",
        "sql",
        "sqlite",
        "git",
        "github",
        "docker",
        "kubernetes",
        "aws",
        "azure",
        "linux",
        "machine learning",
        "deep learning",
        "nlp",
        "computer vision",
        "tensorflow",
        "pytorch",
        "opencv",
        "numpy",
        "pandas",
        "scikit-learn",
        "power bi",
        "tableau",
        "excel",
        "data analysis",
        "data visualization",
        "oop",
        "dbms",
        "problem solving",
        "communication",
        "teamwork",
        "leadership"
    ]

    found_skills = []

    for skill in skills_db:

        pattern = r'\b' + re.escape(skill) + r'\b'

        if re.search(pattern, text):

            found_skills.append(skill)

    return sorted(
        list(set(found_skills))
    )