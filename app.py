import os
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from groq import Groq

# Load environment variables from the .env file
load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "supersecretdevelopmentkey123")

# Initialize the Groq Client safely
api_key = os.getenv("GROQ_API_KEY")
groq_client = None
if api_key:
    groq_client = Groq(api_key=api_key)

@app.route("/", methods=["GET"])
def index():
    """Renders the main layout template input form dashboard."""
    return render_template("index.html")

@app.route("/analyze", methods=["POST"])
def analyze_resume():
    """Handles the async AJAX form payload and sends it to Groq."""
    if not groq_client:
        return jsonify({"error": "Groq API client is not configured. Check your .env file."}), 500

    try:
        resume_text = request.form.get("resume_text", "").strip()
        job_description = request.form.get("job_description", "").strip()

        if not resume_text or not job_description:
            return jsonify({"error": "Both a resume and a job description are required!"}), 400

        system_prompt = (
            "You are an expert technical recruiter and resume ATS optimization engine.\n\n"
            "Analyze the provided resume against the job description. "
            "Provide a highly structured critique containing exactly:\n"
            "1. MATCH SCORE: (Provide a clear percentage score between 0% and 100%)\n"
            "2. KEYWORD GAPS: (List explicit missing terms or tools)\n"
            "3. MISSING SKILLS/CERTIFICATIONS: (Highlight expected frameworks)\n"
            "4. ACTIONABLE IMPROVEMENT SUGGESTIONS: (Provide bullet points)"
        )
        
        user_content = f"--- TARGET JOB DESCRIPTION ---\n{job_description}\n\n--- APPLICANT RESUME TEXT ---\n{resume_text}"

        completion = groq_client.chat.completions.create(
            model="llama-3.1-8b-instant", 
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_content}
            ],
            temperature=0.2
        )

        analysis_result = completion.choices[0].message.content
        return jsonify({"success": True, "analysis": analysis_result})

    except Exception as e:
        return jsonify({"error": f"Internal Server Error: {str(e)}"}), 500

if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    print(f"🚀 Launching Flask Server on port {port}...")
    app.run(host="0.0.0.0", port=port, debug=True)