from PyPDF2 import PdfReader
from docx import Document
import re


def extract_email(text):

    match = re.search(
        r'[\w\.-]+@[\w\.-]+\.\w+',
        text
    )

    return match.group(0) if match else ""


def extract_phone(text):

    match = re.search(
        r'(\+?\d[\d\s\-]{8,15}\d)',
        text
    )

    return match.group(0) if match else ""


def extract_linkedin(text):

    match = re.search(
        r'linkedin\.com/[^\s]+',
        text.lower()
    )

    return match.group(0) if match else ""


def extract_github(text):

    match = re.search(
        r'github\.com/[^\s]+',
        text.lower()
    )

    return match.group(0) if match else ""



# CLEAN EXTRACTED TEXT
def clean_text(text):

    # remove extra spaces
    text = re.sub(r'\s+', ' ', text)

    # remove weird symbols
    text = re.sub(r'[^\x00-\x7F]+', ' ', text)

    return text.strip()

def extract_name(text):

    lines = text.split("\n")

    for line in lines[:10]:

        line = line.strip()

        if len(line.split()) >= 2 and len(line) < 40:

            return line

    return "Candidate"
# MAIN TEXT EXTRACTION
def extract_text(file):

    text = ""

    # PDF FILES
    if file.name.endswith(".pdf"):

        reader = PdfReader(file)

        for page in reader.pages:

            page_text = page.extract_text()

            if page_text:

                text += page_text + "\n"

    # DOCX FILES
    elif file.name.endswith(".docx"):

        doc = Document(file)

        for para in doc.paragraphs:

            text += para.text + "\n"

    # CLEAN FINAL TEXT
    text = clean_text(text)

    return text