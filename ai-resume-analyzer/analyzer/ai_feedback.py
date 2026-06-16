def generate_feedback(
    resume_result,
    job_title
):

    feedback = []

    ats_score = resume_result["ats_score"]

    missing_skills = resume_result["missing_skills"]

    found_skills = resume_result["skills_found"]

    # =========================
    # SCORE FEEDBACK
    # =========================

    if ats_score >= 90:

        feedback.append(
            f"Excellent match for {job_title}. Your resume is highly competitive."
        )

    elif ats_score >= 75:

        feedback.append(
            f"Good match for {job_title}. Small improvements can make your profile stronger."
        )

    elif ats_score >= 60:

        feedback.append(
            f"Moderate match for {job_title}. Consider improving missing skills and project relevance."
        )

    else:

        feedback.append(
            f"Low match for {job_title}. Significant improvements are recommended."
        )

    # =========================
    # MISSING SKILLS
    # =========================

    if missing_skills:

        feedback.append(
            "Important skills missing from your resume:"
        )

        for skill in missing_skills:

            feedback.append(
                f"Add or learn {skill}"
            )

    # =========================
    # PROJECT FEEDBACK
    # =========================

    feedback.append(
        "Add 2-3 projects closely related to your target job role."
    )

    feedback.append(
        "Describe project outcomes using measurable results."
    )

    # =========================
    # EXPERIENCE FEEDBACK
    # =========================

    feedback.append(
        "Use strong action verbs such as Developed, Built, Designed, Implemented, Optimized."
    )

    feedback.append(
        "Quantify achievements wherever possible."
    )

    # =========================
    # ATS FEEDBACK
    # =========================

    feedback.append(
        "Include job-specific keywords naturally throughout your resume."
    )

    feedback.append(
        "Keep resume formatting simple and ATS-friendly."
    )

    # =========================
    # SUMMARY FEEDBACK
    # =========================

    if len(found_skills) < 10:

        feedback.append(
            "Consider highlighting more technical skills in your Skills section."
        )

    feedback.append(
        "Write a strong professional summary aligned with the target role."
    )

    return feedback