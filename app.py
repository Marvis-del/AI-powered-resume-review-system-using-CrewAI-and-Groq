import streamlit as st
import os
import PyPDF2
import io
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(
    page_title="Resume Review Agent",
    page_icon="🤖",
    layout="wide",
)

st.title("🤖 Resume Review Multi-Agent System")
st.caption("Powered by CrewAI · Parser → Reviewer → Coach")

# ── Sidebar ───────────────────────────────────────────────────
with st.sidebar:
    st.header("⚙️ How it works")
    st.markdown("1. 📄 **Parser Agent** extracts your resume info")
    st.markdown("2. 🎯 **Reviewer Agent** scores your fit for the job")
    st.markdown("3. 💡 **Coach Agent** gives 5 improvement tips")
    st.markdown("---")
    st.caption("Model: llama-3.3-70b-versatile via Groq")

# ── Main layout ───────────────────────────────────────────────
col1, col2 = st.columns(2)

with col1:
    st.subheader("📄 Your Resume")
    upload = st.file_uploader("Upload PDF", type=["pdf"])
    resume_text = ""

    if upload:
        reader = PyPDF2.PdfReader(io.BytesIO(upload.read()))
        resume_text = "\n".join(page.extract_text() for page in reader.pages)
        st.success(f"✅ Loaded {len(reader.pages)} page(s)")
        with st.expander("Preview extracted text"):
            st.text(resume_text[:1500] + ("..." if len(resume_text) > 1500 else ""))
    else:
        resume_text = st.text_area(
            "Or paste your resume text here",
            height=300,
            placeholder="John Doe\nSoftware Engineer\n\nSkills: Python, FastAPI...",
        )

with col2:
    st.subheader("💼 Job Description")
    job_description = st.text_area(
        "Paste the job description",
        height=300,
        placeholder="We are looking for a Python Backend Developer with...",
    )

# ── Run button ────────────────────────────────────────────────
st.markdown("---")
run = st.button("🚀 Run Review", type="primary", use_container_width=True)

if run:
    if not resume_text.strip():
        st.error("⚠️ Please upload or paste your resume.")
    elif not job_description.strip():
        st.error("⚠️ Please paste a job description.")
    else:
        from main import run_review

        with st.spinner("🤖 Agents are working... this takes ~30–60 seconds"):
            try:
                result = run_review(resume_text, job_description)
                st.success("✅ Review complete!")
                st.markdown("---")
                st.subheader("📋 Final Review Report")
                st.markdown(str(result))
                st.download_button(
                    label="⬇️ Download Report",
                    data=str(result),
                    file_name="resume_review_report.txt",
                    mime="text/plain",
                )
            except Exception as e:
                st.error(f"❌ Something went wrong: {e}")