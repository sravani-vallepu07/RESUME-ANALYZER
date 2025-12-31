# AI Resume Analyzer

An intelligent web application that analyzes resumes and matches them with job descriptions to provide compatibility scores and actionable insights.

## Features

- 📄 **Multi-format Support**: Upload resumes in PDF, DOCX, or TXT format
- 🔍 **Intelligent Parsing**: Extracts key information including skills, experience, education, and contact details
- 🎯 **Job Matching**: Calculates compatibility score between resume and job description
- 💡 **Actionable Insights**: Provides strengths, missing skills, and recommendations
- 🎨 **Modern UI**: Beautiful, responsive interface with real-time analysis

## Installation & Setup

### Step 1: Navigate to Project Directory
Open your terminal (PowerShell, Command Prompt, or Terminal) and navigate to the project folder:
```bash
cd C:\Users\Admin\OneDrive\Desktop\resume-analyzer
```

### Step 2: Install Python Dependencies
Install all required packages:
```bash
pip install -r requirements.txt
```

**Note:** If you encounter any errors, you can install packages individually:
```bash
pip install Flask PyPDF2 python-docx Werkzeug scikit-learn
pip install spacy
```

### Step 3: Download spaCy Language Model
Download the English language model required for NLP processing:
```bash
python -m spacy download en_core_web_sm
```

## Running the Application

### Step 1: Start the Flask Server
Run the application:
```bash
python app.py
```

You should see output like:
```
 * Serving Flask app 'app'
 * Debug mode: on
WARNING: This is a development server. Do not use it in a production deployment.
 * Running on http://127.0.0.1:5000
Press CTRL+C to quit
```

### Step 2: Open in Browser
Open your web browser and navigate to:
```
http://localhost:5000
```
or
```
http://127.0.0.1:5000
```

### Step 3: Use the Application
1. Upload a PDF resume file
2. Paste the job description in the text area
3. Click "Analyze Resume" button
4. View the results:
   - Match Score (0-100%)
   - Skills Found in Resume
   - Missing Skills

### Step 4: Stop the Server
To stop the server, press `CTRL+C` in the terminal where it's running.

## Troubleshooting

**Issue: Module not found error**
- Solution: Make sure all dependencies are installed: `pip install -r requirements.txt`

**Issue: spaCy model not found**
- Solution: Download the model: `python -m spacy download en_core_web_sm`

**Issue: Port 5000 already in use**
- Solution: Either stop the other application using port 5000, or modify `app.py` to use a different port:
  ```python
  app.run(debug=True, port=5001)  # Change port number
  ```

**Issue: PDF file not uploading**
- Solution: Make sure the file is a valid PDF and not corrupted

## Project Structure

```
AI-Resume-Analyzer/
│
├── app.py                 # Flask application and routes
├── resume_parser.py       # Resume parsing logic
├── job_matcher.py         # Job matching algorithm
├── requirements.txt       # Python dependencies
├── templates/
│   └── index.html         # Main web interface
├── static/
│   └── style.css          # Styling
└── README.md              # Documentation
```

## Dependencies

- Flask 3.0.0 - Web framework
- PyPDF2 3.0.1 - PDF parsing
- python-docx 1.1.0 - DOCX parsing
- Werkzeug 3.0.1 - WSGI utilities

## How It Works

1. **Resume Parsing**: Extracts text from uploaded resume files and identifies:
   - Contact information (email, phone)
   - Skills and technologies
   - Education background
   - Years of experience

2. **Job Matching**: Analyzes the job description and compares it with the resume:
   - Skill matching (technical and soft skills)
   - Keyword overlap analysis
   - Experience requirements matching

3. **Scoring**: Calculates a compatibility score (0-100%) based on:
   - Skill match (40% weight)
   - Keyword match (30% weight)
   - Experience match (30% weight)

4. **Analysis**: Provides detailed feedback including:
   - Identified strengths
   - Missing skills
   - Personalized recommendations

## Limitations

- Resume parsing accuracy depends on document structure
- Skill detection uses keyword matching (may miss context)
- Experience extraction uses pattern matching (may not be 100% accurate)

## Future Enhancements

- Support for more file formats
- Machine learning-based skill extraction
- Resume optimization suggestions
- Export analysis reports
- Integration with job boards

## License

This project is open source and available for educational purposes.

