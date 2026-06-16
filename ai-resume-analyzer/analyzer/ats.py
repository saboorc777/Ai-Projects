from analyzer.skill_extractor import extract_skills
from analyzer.job_roles import JOB_ROLES
from analyzer.job_mapper import map_job_title


def get_required_skills(job_title):

    mapped_role = map_job_title(job_title)

    if mapped_role:
        return JOB_ROLES.get(
            mapped_role,
            []
        )

    title = job_title.lower().strip()

    if title in JOB_ROLES:
        return JOB_ROLES[title]

    return []


def analyze_resume_with_ai(
    resume_text,
    job_title
):

    # =========================
    # SKILL EXTRACTION
    # =========================

    found_skills = extract_skills(
        resume_text
    )

    found_skills = sorted(
        list(set(found_skills))
    )

    # =========================
    # REQUIRED SKILLS
    # =========================

    required_skills = get_required_skills(
        job_title
    )

    required_skills = sorted(
        list(set(required_skills))
    )

    # =========================
    # MISSING SKILLS
    # =========================

    found_lower = [
        skill.lower()
        for skill in found_skills
    ]

    missing_skills = []

    for skill in required_skills:

        if skill.lower() not in found_lower:

            missing_skills.append(
                skill
            )

    # =========================
    # MATCHED SKILLS
    # =========================

    matched_skills = []

    for skill in required_skills:

        if skill.lower() in found_lower:

            matched_skills.append(
                skill
            )

    # =========================
    # ATS SCORE
    # =========================

    if required_skills:

        ats_score = int(
            (
                len(matched_skills)
                /
                len(required_skills)
            )
            * 100
        )

    else:

        ats_score = 0

    # =========================
    # RELIABILITY
    # =========================

    if ats_score >= 80:

        reliability = (
            "Highly Suitable"
        )

    elif ats_score >= 60:

        reliability = (
            "Moderately Suitable"
        )

    elif ats_score >= 40:

        reliability = (
            "Partially Suitable"
        )

    else:

        reliability = (
            "Not Suitable"
        )

    # =========================
    # SUGGESTIONS
    # =========================

    suggestions = []

    for skill in missing_skills:

        suggestions.append(
            f"Add {skill} skill to your resume"
        )

    if ats_score < 70:

        suggestions.append(
            "Add more projects related to this role"
        )

        suggestions.append(
            "Improve resume summary section"
        )

        suggestions.append(
            "Highlight achievements with measurable results"
        )

        suggestions.append(
            "Use ATS-friendly keywords"
        )

    if ats_score >= 80:

        suggestions.append(
            "Your profile is strong for this role"
        )

    # =========================
    # FINAL RESULT
    # =========================

    return {

        "skills_found":
        found_skills,

        "required_skills":
        required_skills,

        "matched_skills":
        matched_skills,

        "missing_skills":
        missing_skills,

        "ats_score":
        ats_score,

        "match_percentage":
        ats_score,

        "reliability":
        reliability,

        "suggestions":
        suggestions
    }