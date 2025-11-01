import streamlit as st
from sentence_transformers import SentenceTransformer, util
import PyPDF2
import re

# Load BERT model
@st.cache_resource
def load_model():
    return SentenceTransformer('all-MiniLM-L6-v2')

model = load_model()

# Skill keywords for simple detection
SKILL_LIST = [
    "python","java","sql","c++","javascript","html","css","react","node",
    "machine learning","deep learning","nlp","data visualization",
    "pandas","numpy","power bi","git","ai","django","flask","spring","hibernate"
]

# Function to extract text from uploaded PDF
def extract_text_from_pdf(uploaded_file):
    text = ""
    pdf_reader = PyPDF2.PdfReader(uploaded_file)
    for page in pdf_reader.pages:
        text += page.extract_text()
    return text.lower()

# Skill extraction from text
def extract_skills(text):
    return [skill for skill in SKILL_LIST if skill in text]

# Compute semantic similarity score using BERT
def get_semantic_score(resume_text, jd_text):
    emb_resume = model.encode(resume_text, convert_to_tensor=True)
    emb_jd = model.encode(jd_text, convert_to_tensor=True)
    score = util.pytorch_cos_sim(emb_resume, emb_jd).item()
    return round(score * 100, 2)

# Generate personalized feedback
def generate_feedback(score, missing_skills):
    if score >= 80:
        return f"Excellent match! 🎯 Your resume aligns strongly with the job description."
    elif 60 <= score < 80:
        feedback = f"Good match 👍. You’re close! Try adding more details about: {', '.join(missing_skills)}." if missing_skills else "Good match 👍. You’re close! Emphasize relevant experiences more clearly."
        return feedback
    elif 40 <= score < 60:
        feedback = f"Moderate match ⚙️. Add or highlight these skills: {', '.join(missing_skills)}." if missing_skills else "Moderate match ⚙️. Include more job-related terms."
        return feedback
    else:
        feedback = f"Low match ❗ Try aligning your resume with the JD by adding: {', '.join(missing_skills)}." if missing_skills else "Low match ❗ Revise your resume to better reflect the job description."
        return feedback

# Streamlit UI
st.set_page_config(page_title="AI Resume Screening Bot", layout="centered", page_icon="🧠")
st.title("🧠 AI Resume Screening Bot ")
st.caption("Analyze your resume against a job description using BERT-based similarity and get personalized feedback!")

uploaded_file = st.file_uploader("📂 Upload Your Resume (PDF)", type=["pdf"])
jd_text = st.text_area("📄 Paste Job Description Here")

if st.button("🚀 Analyze Resume"):
    if uploaded_file is not None and jd_text.strip():
        resume_text = extract_text_from_pdf(uploaded_file)

        jd_text_clean = re.sub(r'\s+', ' ', jd_text.lower())

        resume_skills = extract_skills(resume_text)
        jd_skills = extract_skills(jd_text_clean)
        missing_skills = [skill for skill in jd_skills if skill not in resume_skills]

        match_score = get_semantic_score(resume_text, jd_text_clean)
        feedback = generate_feedback(match_score, missing_skills)

        # Display Results
        st.markdown(f"### ✨ Match Score: {match_score}%")
        st.progress(int(match_score))
        st.markdown(f"**Skills in Job Description:** {', '.join(jd_skills) if jd_skills else 'None found'}")
        st.markdown(f"**Skills Found in Resume:** {', '.join(resume_skills) if resume_skills else 'None found'}")
        if missing_skills:
            st.error(f"**Missing Skills:** {', '.join(missing_skills)}")
        else:
            st.success("✅ No missing skills detected!")

        st.info(f"💡 {feedback}")
    else:
        st.warning("Please upload a resume and paste the job description.")
