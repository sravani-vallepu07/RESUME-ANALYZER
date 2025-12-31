import re
from collections import Counter

def normalize_skill_synonyms(text):
    """
    Normalize skill synonyms in text.
    - ML = machine learning
    - DL = deep learning  
    - NLP = natural language processing
    - Data science = includes ML, DL, NLP
    
    Args:
        text (str): Input text
        
    Returns:
        str: Normalized text with synonyms replaced
    """
    text_lower = text.lower()
    
    # Replace abbreviations with full forms (with word boundaries)
    # ML → machine learning
    text_lower = re.sub(r'\bml\b', 'machine learning', text_lower)
    # DL → deep learning
    text_lower = re.sub(r'\bdl\b', 'deep learning', text_lower)
    # NLP → natural language processing
    text_lower = re.sub(r'\bnlp\b', 'natural language processing', text_lower)
    
    # If data science is present, ensure ML, DL, NLP are also considered present
    data_science_keywords = ["data science", "data scientist", "datascience", "data-science"]
    has_data_science = any(keyword in text_lower for keyword in data_science_keywords)
    
    if has_data_science:
        # Add the expanded skills if not already present
        if 'machine learning' not in text_lower:
            text_lower += ' machine learning'
        if 'deep learning' not in text_lower:
            text_lower += ' deep learning'
        if 'natural language processing' not in text_lower and 'nlp' not in text_lower:
            text_lower += ' natural language processing'
    
    return text_lower

def match_resume_job(resume_text, job_text):
    """
    Calculate match score between resume and job description using rule-based matching.
    
    Scoring Algorithm:
    1. Exact Word Match (Score 10):
       - If words from job description match exactly in resume → Score: 10
    
    2. Skill-Based Match (Score 8-10):
       - If job-related skills are present in resume → Score: 8-10
       - Higher score if more skills match
    
    3. Low Match (Score < 8):
       - Few or no matches → Lower score
    
    Args:
        resume_text (str): Text content from the resume
        job_text (str): Job description text
        
    Returns:
        float: Match score from 0.0 to 10.0
    """
    # Normalize synonyms in both texts
    resume_lower = normalize_skill_synonyms(resume_text)
    job_lower = normalize_skill_synonyms(job_text)
    
    # Common stop words to ignore
    stop_words = {
        'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 
        'of', 'with', 'by', 'is', 'are', 'was', 'were', 'been', 'be', 'have', 
        'has', 'had', 'do', 'does', 'did', 'will', 'would', 'should', 'could',
        'may', 'might', 'must', 'can', 'this', 'that', 'these', 'those', 'i',
        'you', 'he', 'she', 'it', 'we', 'they', 'what', 'which', 'who', 'when',
        'where', 'why', 'how', 'all', 'each', 'every', 'both', 'few', 'more',
        'most', 'other', 'some', 'such', 'no', 'nor', 'not', 'only', 'own',
        'same', 'so', 'than', 'too', 'very', 's', 't', 'can', 'will', 'just'
    }
    
    # Extract meaningful words from job description (remove stop words, punctuation)
    job_words = re.findall(r'\b[a-z]+\b', job_lower)
    job_important_words = [w for w in job_words if len(w) > 2 and w not in stop_words]
    
    # Count word frequencies in job description
    job_word_counts = Counter(job_important_words)
    
    # Common technical skills/keywords (includes synonyms)
    # Note: After normalization, ML→machine learning, DL→deep learning, NLP→natural language processing
    skill_keywords = [
        'python', 'java', 'javascript', 'sql', 
        'machine learning',  # ML is normalized to this
        'deep learning',     # DL is normalized to this
        'natural language processing',  # NLP is normalized to this
        'react', 'node', 'django', 'flask', 'aws', 'docker', 'kubernetes',
        'git', 'mongodb', 'postgresql', 'mysql', 'html', 'css', 'api', 'rest',
        'data science', 'data scientist', 'analyst', 'developer', 'engineer',
        'programming', 'software', 'web', 'application', 'database', 'backend',
        'frontend', 'fullstack', 'agile', 'scrum', 'testing', 'debugging'
    ]
    
    # Extract skills from job description
    job_skills = []
    for skill in skill_keywords:
        if skill in job_lower:
            job_skills.append(skill)
    
    # Step 1: Check exact word matches
    matched_words = []
    for word, count in job_word_counts.most_common(20):  # Check top 20 important words
        if word in resume_lower:
            matched_words.append(word)
    
    # Step 2: Check skill matches in resume
    matched_skills = []
    for skill in job_skills:
        if skill in resume_lower:
            matched_skills.append(skill)
    
    # Calculate score
    if len(job_important_words) == 0:
        # If no important words found, use skill-based scoring
        if len(job_skills) == 0:
            return 0.0
        skill_match_ratio = len(matched_skills) / len(job_skills) if job_skills else 0
        return round(8.0 + (skill_match_ratio * 2.0), 2)  # Score between 8-10
    
    # Calculate word match ratio
    word_match_ratio = len(matched_words) / len(set(job_important_words[:20]))  # Check top 20 unique words
    
    # Calculate skill match ratio
    skill_match_ratio = len(matched_skills) / len(job_skills) if job_skills else 0
    
    # Scoring logic:
    # 1. High exact word match (>= 0.7) → Score: 10
    # 2. Good word match (0.5-0.7) + skills present → Score: 9-10
    # 3. Moderate word match (0.3-0.5) + skills present → Score: 8-9
    # 4. Low word match but skills present → Score: 7-8
    # 5. Very low match → Score: 0-7
    
    if word_match_ratio >= 0.7:
        # Excellent match - exact words match well → Score: 10
        score = 10.0
    elif word_match_ratio >= 0.5:
        # Good match
        if skill_match_ratio >= 0.5:
            score = 9.0 + (word_match_ratio - 0.5) * 5.0  # 9.0 to 10.0
        else:
            score = 8.0 + (word_match_ratio - 0.3) * 5.0  # 8.0 to 9.0
    elif word_match_ratio >= 0.3:
        # Moderate match
        if skill_match_ratio >= 0.5:
            score = 8.5 + (word_match_ratio - 0.3) * 2.5  # 8.5 to 9.0
        else:
            score = 7.0 + (word_match_ratio - 0.1) * 5.0  # 7.0 to 8.0
    elif skill_match_ratio >= 0.5:
        # Low word match but good skill match
        score = 8.0 + skill_match_ratio * 2.0  # 8.0 to 10.0
    elif skill_match_ratio > 0:
        # Some skills present but low word match
        score = 5.0 + skill_match_ratio * 3.0  # 5.0 to 8.0
    else:
        # Very low match
        score = word_match_ratio * 7.0  # 0.0 to 7.0
    
    # Ensure score is between 0 and 10
    score = max(0.0, min(10.0, score))
    
    return round(score, 2)
