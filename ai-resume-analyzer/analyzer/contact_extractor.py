import re


def extract_email(text):

    emails = re.findall(
        r'[\w\.-]+@[\w\.-]+\.\w+',
        text
    )

    if emails:
        return emails[0]

    return ""


def extract_phone(text):

    phones = re.findall(
        r'(\+?\d[\d\s\-]{8,15}\d)',
        text
    )

    if phones:
        return phones[0]

    return ""


def extract_linkedin(text):

    links = re.findall(
        r'(https?:\/\/(?:www\.)?linkedin\.com\/[^\s]+)',
        text,
        re.IGNORECASE
    )

    if links:
        return links[0]

    return ""