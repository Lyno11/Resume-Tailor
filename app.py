import streamlit as st
import os
from dotenv import load_dotenv

from resume_parser import extract_text
from ai_agent import tailor_resume, configure_gemini
from doc_generator import create_tailored_docx

# Load environment variables
load_dotenv()

st.set_page_config(page_title="AI Resume Tailor", page_icon="📄", layout="centered")

st.title("🌟 AI Resume Tailor")
st.markdown("""
Welcome to the AI Resume Tailor! 
Upload your existing resume and provide a job description. 
Our Gemini-powered AI will tailor your resume to highlight the most relevant skills and experiences.
""")

# Check for API key
api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    st.warning("⚠️ GEMINI_API_KEY is not set. Please enter it below to begin.")
    user_api_key = st.text_input("Gemini API Key", type="password")
    if user_api_key:
        os.environ["GEMINI_API_KEY"] = user_api_key
        st.success("API Key saved for this session!")
    else:
        st.stop()

# Input section
st.subheader("1. Upload Resume")
resume_file = st.file_uploader("Upload your current resume (PDF or DOCX)", type=["pdf", "docx"])

st.subheader("2. Job Description")
job_description = st.text_area("Paste the job description here", height=200)

st.subheader("3. Generate Tailored Resume")
if st.button("✨ Tailor My Resume", type="primary"):
    if not resume_file:
        st.error("Please upload a resume first.")
    elif not job_description.strip():
        st.error("Please provide a job description.")
    else:
        with st.spinner("Parsing resume..."):
            try:
                resume_text = extract_text(resume_file, resume_file.name)
            except Exception as e:
                st.error(f"Error reading resume: {e}")
                st.stop()
                
        with st.spinner("Using Gemini AI to tailor your resume... (This may take a minute)"):
            try:
                tailored_json = tailor_resume(job_description, resume_text)
            except Exception as e:
                st.error(f"Error from AI Agent: {e}")
                st.stop()
                
        with st.spinner("Generating beautiful Word document..."):
            try:
                docx_stream = create_tailored_docx(tailored_json)
                st.success("🎉 Your tailored resume is ready!")

                # Display matching skills
                matching_skills = tailored_json.get("matching_skills", [])
                if matching_skills:
                    st.info(f"💡 **Matching Skills Found:** {', '.join(matching_skills)}")
                
                st.download_button(
                    label="💾 Download Tailored Resume (.docx)",
                    data=docx_stream,
                    file_name="Tailored_Resume.docx",
                    mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
                )
            except Exception as e:
                st.error(f"Error generating document: {e}")

st.markdown("---")
st.markdown("Built with ❤️ using Streamlit, Google Gemini, and Python-Docx.")
