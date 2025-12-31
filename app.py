from flask import Flask, render_template, request
from resume_parser import extract_text_from_pdf, extract_skills
from job_matcher import match_resume_job

app = Flask(__name__)

SKILLS = ["python", "java", "sql", "machine learning", "nlp", "deep learning", "react"]

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        resume = request.files["resume"]
        job_desc = request.form["job"]

        resume_text = extract_text_from_pdf(resume)
        skills = extract_skills(resume_text, SKILLS)
        score = match_resume_job(resume_text, job_desc)
        
        # Convert score from 0-10 scale to 0-100 percentage for display
        score_percentage = round(score * 10, 2)

        missing_skills = set(SKILLS) - set(skills)

        return render_template(
            "index.html",
            score=score_percentage,
            skills=skills,
            missing=missing_skills
        )

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True, host='127.0.0.1', port=5000, use_reloader=False)
