import PyPDF2
import re

def extract_text_from_pdf(file):
    reader = PyPDF2.PdfReader(file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text

def extract_skills(text, skill_list):
    """
    Extract skills from text, handling synonyms:
    - ML = machine learning (same)
    - DL = deep learning (same)
    - NLP = natural language processing (same)
    - Data science includes ML, DL, NLP
    """
    text_lower = text.lower()
    skills_found = set()
    
    # Normalize synonyms using word boundaries
    text_normalized = re.sub(r'\bml\b', 'machine learning', text_lower)
    text_normalized = re.sub(r'\bdl\b', 'deep learning', text_normalized)
    text_normalized = re.sub(r'\bnlp\b', 'natural language processing', text_normalized)

    # Check for data science (as phrase, not just tokens)
    data_science_keywords = ["data science", "data scientist", "datascience", "data-science"]
    has_data_science = any(keyword in text_normalized for keyword in data_science_keywords)
    
    # If data science is found, automatically include ML, DL, NLP
    if has_data_science:
        # Map to the actual skill names in the skill list
        data_science_skills_mapping = {
            "machine learning": ["machine learning", "ml"],
            "deep learning": ["deep learning", "dl"],
            "nlp": ["nlp", "natural language processing"]
        }
        
        for skill_in_list in skill_list:
            skill_lower = skill_in_list.lower()
            # Check if this skill is part of data science skills
            for ds_skill, variations in data_science_skills_mapping.items():
                if any(var in skill_lower for var in variations):
                    skills_found.add(skill_in_list)

    # Extract skills - check in normalized text
    for skill in skill_list:
        skill_lower = skill.lower()
        # Check if skill appears in normalized text
        if skill_lower in text_normalized:
            skills_found.add(skill)
        # Also check original text
        elif skill_lower in text_lower:
            skills_found.add(skill)

    return list(skills_found)
