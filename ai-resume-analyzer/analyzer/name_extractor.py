import re


def extract_name(resume_text):

    lines = resume_text.split("\n")

    for line in lines[:10]:

        line = line.strip()

        if len(line.split()) >= 2 and len(line.split()) <= 4:

            if not any(
                word.lower() in line.lower()
                for word in [
                    "email",
                    "phone",
                    "contact",
                    "linkedin",
                    "github"
                ]
            ):

                return line

    return "Candidate"