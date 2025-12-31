"""
Test script to verify if the match score is consistent (deterministic)
for the same inputs.

Run this script to test if identical inputs produce identical scores.
"""
from job_matcher import match_resume_job

# Test with same inputs multiple times
resume_text = "Python developer with 5 years experience in machine learning and data science. Proficient in SQL, React, and deep learning. Strong background in NLP."
job_text = "We are looking for a Python developer with machine learning experience. Knowledge of NLP and deep learning required. SQL skills preferred."

print("Testing Score Consistency")
print("=" * 50)
print(f"Resume: {resume_text[:50]}...")
print(f"Job: {job_text[:50]}...")
print("=" * 50)
print("\nRunning 5 times with SAME inputs:\n")

scores = []
for i in range(5):
    score = match_resume_job(resume_text, job_text)
    scores.append(score)
    print(f"Run {i+1}: {score}%")

print("\n" + "=" * 50)
if len(set(scores)) == 1:
    print("CONSISTENT: All scores are identical!")
    print(f"   Score: {scores[0]}%")
    print("\nConclusion: The algorithm is deterministic.")
else:
    print("INCONSISTENT: Scores differ!")
    print(f"   Scores: {scores}")
    print(f"   Min: {min(scores)}%, Max: {max(scores)}%")
    print(f"   Difference: {max(scores) - min(scores)}%")

print("=" * 50)

