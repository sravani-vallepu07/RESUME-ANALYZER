# Quick Start Guide - AI Resume Analyzer

## 🚀 Quick Setup (First Time Only)

### 1. Open Terminal/PowerShell
Navigate to your project folder:
```powershell
cd C:\Users\Admin\OneDrive\Desktop\resume-analyzer
```

### 2. Install Dependencies
```powershell
pip install -r requirements.txt
```

### 3. Download spaCy Model
```powershell
python -m spacy download en_core_web_sm
```

---

## ▶️ Running the Application

### Start the Server
```powershell
python app.py
```

**Expected Output:**
```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
Press CTRL+C to quit
```

### Open in Browser
Go to: **http://localhost:5000**

### Stop the Server
Press `CTRL+C` in the terminal

---

## 📋 Command Summary

| Action | Command |
|--------|---------|
| **Install dependencies** | `pip install -r requirements.txt` |
| **Download spaCy model** | `python -m spacy download en_core_web_sm` |
| **Run application** | `python app.py` |
| **Stop server** | Press `CTRL+C` |

---

## ✅ Verification Checklist

- [ ] Python is installed (`python --version`)
- [ ] All dependencies installed (`pip list`)
- [ ] spaCy model downloaded (`python -m spacy info en_core_web_sm`)
- [ ] Server starts without errors
- [ ] Browser can access http://localhost:5000

---

## 🔧 Common Issues

**"ModuleNotFoundError"**
```powershell
pip install Flask PyPDF2 python-docx scikit-learn spacy
```

**"spacy model not found"**
```powershell
python -m spacy download en_core_web_sm
```

**"Port already in use"**
- Close other applications using port 5000
- Or change port in `app.py`: `app.run(debug=True, port=5001)`

