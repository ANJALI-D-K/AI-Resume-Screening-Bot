# 🧠 AI Resume Screening Bot (Semantic Version)

This AI-powered tool helps users evaluate how well their resume matches a specific job description using **semantic similarity** and **skill analysis**.

## 🚀 Features

* Upload resume (PDF)
* Paste job description
* Get **semantic similarity score** using BERT
* Detect **skills and missing skills**
* Receive **personalized feedback**
* Ready-to-run in Streamlit

## 🧩 Tech Stack

* Python 🐍
* Streamlit
* Sentence Transformers (`all-MiniLM-L6-v2`)
* PyPDF2

## ⚙️ Installation

```bash
git clone https://github.com/<your-username>/AI-Resume-Screening-Bot.git
cd AI-Resume-Screening-Bot
pip install -r requirements.txt
streamlit run app.py
```

## 📁 Sample Files

Use these to test the project quickly:

* `sample_data/sample_resume.pdf`
* `sample_data/sample_job_description.txt`

## 📊 Example Output

* **Match Score:** 70.4%
* **Skills in Resume:** Python, SQL
* **Missing Skills:** Django, API Design
* **Feedback:** “Moderate match ⚙️. Add or highlight these skills: Django, API Design.”

## 📘 How It Works

1. Reads and extracts text from PDF resume.
2. Encodes both resume and job description using **Sentence-BERT** embeddings.
3. Calculates **semantic similarity** score.
4. Identifies overlapping and missing skills.
5. Generates human-like feedback on resume alignment.

## 👩‍💻 Author

Developed by **Anjali Katpure**

---

⭐ *Fork, star, or contribute to improve the tool!*
