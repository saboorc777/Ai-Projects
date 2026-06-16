from analyzer.ats import analyze_resume_with_ai
import re
from datetime import datetime

from analyzer.skill_extractor import extract_skills


# ==========================
# NAME EXTRACTION
# ==========================

def extract_name(resume_text):

    lines = resume_text.split("\n")

    for line in lines[:10]:

        line = line.strip()

        if len(line.split()) >= 2 and len(line.split()) <= 4:

            if not any(char.isdigit() for char in line):

                return line

    return "Candidate"


# ==========================
# EMAIL EXTRACTION
# ==========================

def extract_email(resume_text):

    match = re.search(
        r'[\w\.-]+@[\w\.-]+\.\w+',
        resume_text
    )

    return match.group() if match else ""


# ==========================
# PHONE EXTRACTION
# ==========================

def extract_phone(resume_text):

    match = re.search(
        r'(\+?\d[\d\s\-]{8,15})',
        resume_text
    )

    return match.group().strip() if match else ""


# ==========================
# LINKEDIN EXTRACTION
# ==========================

def extract_linkedin(resume_text):

    match = re.search(
        r'(https?:\/\/)?(www\.)?linkedin\.com\/[^\s]+',
        resume_text,
        re.IGNORECASE
    )

    return match.group() if match else ""


# ==========================
# GITHUB EXTRACTION
# ==========================

def extract_github(resume_text):

    match = re.search(
        r'(https?:\/\/)?(www\.)?github\.com\/[^\s]+',
        resume_text,
        re.IGNORECASE
    )

    return match.group() if match else ""


# ==========================
# COVER LETTER GENERATOR
# ==========================

def generate_cover_letter(
    resume_text,
    job_title
):

    name = extract_name(resume_text)

    email = extract_email(resume_text)

    phone = extract_phone(resume_text)

    linkedin = extract_linkedin(
        resume_text
    )

    github = extract_github(
        resume_text
    )

    analysis = analyze_resume_with_ai(
        resume_text,
        job_title
    )

    matched_skills = analysis[
        "matched_skills"
    ]

    missing_skills = analysis[
        "missing_skills"
    ]

    ats_score = analysis[
        "ats_score"
    ]

    matched_text = ", ".join(
        matched_skills[:10]
    )

    if not matched_text:

        matched_text = (
            "relevant technical skills"
        )

    if missing_skills:

        missing_text = ", ".join(
            missing_skills[:5]
        )

    else:

        missing_text = "None"

    today = datetime.now().strftime(
        "%d %B %Y"
    )

    cover_letter = f"""
{name}
Email: {email}

Date: {today}

Hiring Manager
[Company Name]

Subject: Application for {job_title.title()} Position

Dear Hiring Manager,

I am excited to apply for the {job_title.title()} position.

Based on my background and project experience, I have developed practical skills in {matched_text}. My academic learning, personal projects, and continuous self-improvement have helped me build a strong technical foundation and problem-solving mindset.

Throughout my learning journey, I have worked on multiple technical projects where I applied software development principles, collaborated effectively, and continuously enhanced my technical capabilities.

I am highly motivated to contribute to your organization, learn from experienced professionals, and help deliver impactful solutions.

I am confident that my dedication, adaptability, and technical abilities would allow me to become a valuable member of your team.

Thank you for your time and consideration.

I would welcome the opportunity to discuss my qualifications further.

Sincerely,

{name}
Email: {email}
"""

    return cover_letter