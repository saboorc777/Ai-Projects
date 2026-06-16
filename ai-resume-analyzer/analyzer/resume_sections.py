def analyze_resume_sections(resume_text):

    text = resume_text.lower()

    sections = {

        "Summary":
        any(keyword in text for keyword in [
            "summary",
            "profile",
            "objective",
            "about me"
        ]),

        "Education":
        any(keyword in text for keyword in [
            "education",
            "degree",
            "university",
            "college"
        ]),

        "Skills":
        any(keyword in text for keyword in [
            "skills",
            "technical skills"
        ]),

        "Projects":
        any(keyword in text for keyword in [
            "project",
            "projects"
        ]),

        "Experience":
        any(keyword in text for keyword in [
            "experience",
            "employment",
            "work history",
            "internship"
        ]),

        "Certifications":
        any(keyword in text for keyword in [
            "certification",
            "certifications",
            "certificate"
        ]),

        "Achievements":
        any(keyword in text for keyword in [
            "achievement",
            "achievements",
            "awards"
        ])
    }

    return sections