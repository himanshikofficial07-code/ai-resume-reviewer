# ?? AI Resume Reviewer & ATS Optimization Engine

An intelligent, full-stack career-tech application that reviews applicant resumes against target job descriptions using the state-of-the-art **Groq Llama-3.1-8b-instant** inference framework. This tool provides real-time scoring, structural keyword gap analysis, and professional improvement breakdowns.

---

## ??? Tech Stack & System Architecture

- **Backend Framework:** Python Flask (Micro-services paradigm)
- **AI Inference Layer:** Groq Cloud API SDK (\llama-3.1-8b-instant\)
- **Frontend Layer:** Responsive HTML5, Tailwind CSS, Async AJAX/Fetch Streams
- **Environment Management:** Python Virtual Environments (\env\), \python-dotenv\

---

## ?? Quick Setup & Installation

Follow these steps to spin up the server locally:

### 1. Clone & Navigate into the Project Root
\\\powershell
git clone <your-repository-url>
cd ai-resume-reviewer
\\\

### 2. Initialize and Activate the Virtual Environment
\\\powershell
# Create venv
python -m venv venv

# Activate venv on Windows PowerShell
.\\venv\\Scripts\\Activate.ps1
\\\

### 3. Install Dependencies
\\\powershell
pip install -r requirements.txt
\\\

### 4. Launch the Application Server
\\\powershell
python app.py
\\\
Open **\http://127.0.0.1:5000\** in your browser to interact with the interface.

---
*Developed as part of the 2026 Engineering Portfolio Cohort Development Milestone.*
