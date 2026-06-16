import streamlit as st

from analyzer.resume_sections import analyze_resume_sections
from analyzer.parser import extract_text
from analyzer.ats import analyze_resume_with_ai
from analyzer.ai_feedback import generate_feedback
from analyzer.cover_letter import generate_cover_letter
import os
import streamlit as st
from analyzer.pdf_generator import (
    create_cover_letter_pdf
)
def load_css(file_name):

    with open(
        file_name,
        "r",
        encoding="utf-8"
    ) as f:

        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

with st.sidebar:

    dark_mode = st.toggle(
        "🌙 Dark Mode"
    )



    st.title("🚀 Resume Analyzer")

if dark_mode:

    load_css("styles/dark.css")

else:

    load_css("styles/light.css"),

unsafe_allow_html=True





st.set_page_config(
page_title="AI Resume Analyzer",
page_icon="🚀",
layout="wide"
)
# =====================================

# HEADER

# =====================================

st.markdown("""
<div class="hero-section">

<div class="hero-title">
🚀 AI Resume Analyzer
</div>

<div class="hero-subtitle">
Analyze Resume • ATS Score • Missing Skills • AI Feedback • Cover Letter
</div>

</div>
""", unsafe_allow_html=True)

# =====================================

# INPUTS

# =====================================

job_title = st.text_input(
"🎯 Enter Job Title"
)

uploaded_file = st.file_uploader(
"📄 Upload Resume",
type=["pdf", "docx"]
)

# =====================================

# MAIN

# =====================================

if uploaded_file and job_title:

    resume_text = extract_text(
        uploaded_file
    )

    st.success(
        "✅ Resume Uploaded Successfully"
    )

    with st.expander(
        "📄 View Extracted Resume Text"
    ):
        st.write(resume_text)

btn1, btn2, btn3 = st.columns(3)

with btn1:
        analyze_btn = st.button(
            "🚀 Analyze Resume"
    )

with btn2:
        feedback_btn = st.button(
            "🧠 AI Feedback"
    )

with btn3:
        cover_btn = st.button(
            "📩 Cover Letter"
    )

# =================================
# ANALYZE RESUME
# =================================

if analyze_btn:

    result = analyze_resume_with_ai(
        resume_text,
        job_title
    )

    sections = analyze_resume_sections(
        resume_text
    )

    m1, m2, m3, m4 = st.columns(4)

    with m1:
        st.metric(
            "ATS Score",
            f"{result['ats_score']}%"
        )

    with m2:
        st.metric(
            "Skills Found",
            len(result["skills_found"])
        )

    with m3:
        st.metric(
            "Matched Skills",
            len(result["matched_skills"])
        )

    with m4:
        st.metric(
            "Missing Skills",
            len(result["missing_skills"])
        )

    st.subheader("🧠 ATS Score")

    st.progress(
        result["ats_score"] / 100
    )

    st.subheader(
        "🎯 Job Compatibility"
    )

    st.success(
        result["reliability"]
    )

    st.subheader(
        "⭐ Required Skills"
    )

    if result["required_skills"]:

        st.write(
            ", ".join(
                result["required_skills"]
            )
        )

    else:

        st.warning(
            "No skill mapping found for this role."
        )

    col1, col2 = st.columns(2)

    with col1:

        st.subheader(
            "✅ Skills Found"
        )

        for skill in result["skills_found"]:

            st.write(
                f"✔ {skill}"
            )

        st.subheader(
            "🎯 Matched Skills"
        )

        for skill in result["matched_skills"]:

            st.write(
                f"✅ {skill}"
            )

    with col2:

        st.subheader(
            "❌ Missing Skills"
        )

        if result["missing_skills"]:

            for skill in result["missing_skills"]:

                st.write(
                    f"❌ {skill}"
                )

        else:

            st.success(
                "No Missing Skills"
            )

    st.subheader(
        "📑 Resume Sections Analysis"
    )

    left_col, right_col = st.columns(2)

    section_items = list(
        sections.items()
    )

    midpoint = len(
        section_items
    ) // 2

    with left_col:

        for section, exists in section_items[:midpoint]:

            if exists:

                st.success(
                    f"✔ {section}"
                )

            else:

                st.error(
                    f"❌ {section}"
                )

    with right_col:

        for section, exists in section_items[midpoint:]:

            if exists:

                st.success(
                    f"✔ {section}"
                )

            else:

                st.error(
                    f"❌ {section}"
                )

    st.subheader(
        "💡 Suggestions"
    )

    for suggestion in result["suggestions"]:

        st.write(
            f"• {suggestion}"
        )

# =================================
# AI FEEDBACK
# =================================

if feedback_btn:

    result = analyze_resume_with_ai(
        resume_text,
        job_title
    )

    feedback = generate_feedback(
        result,
        job_title
    )

    st.subheader(
        "🧠 AI Feedback"
    )

    if isinstance(
        feedback,
        list
    ):

        for item in feedback:

            st.write(
                f"• {item}"
            )

    else:

        st.write(
            feedback
        )

# =================================
# COVER LETTER
# =================================
if cover_btn:

    letter = generate_cover_letter(
        resume_text,
        job_title
    )

    st.subheader(
        "📩 Cover Letter"
    )

    st.text_area(
        "Generated Cover Letter",
        value=letter,
        height=450
    )

    pdf_file = create_cover_letter_pdf(
        letter
    )

    st.download_button(

        label="⬇ Download Cover Letter PDF",

        data=pdf_file,

        file_name="Cover_Letter.pdf",

        mime="application/pdf"
    )

else:


    st.info(
    "📄 Upload Resume and Enter Job Title to Start Analysis."
)


# =====================================

# FOOTER

# =====================================

st.markdown("---")

st.markdown(
"""

<center>

AI Resume Analyzer v1.0

</center>
""",
    unsafe_allow_html=True
)
