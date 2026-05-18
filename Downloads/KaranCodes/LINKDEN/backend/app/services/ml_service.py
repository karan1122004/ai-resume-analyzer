import spacy
from sentence_transformers import SentenceTransformer, util
import fitz  # PyMuPDF
import io
import re

# Load NLP models (in production, they should be loaded on startup or lazy-loaded)
nlp = spacy.load("en_core_web_sm")
model = SentenceTransformer('all-MiniLM-L6-v2')

TECH_SKILLS_DB = {
    "python", "java", "c++", "c", "javascript", "react", "angular", "vue", "html", "css",
    "sql", "nosql", "mongodb", "postgresql", "mysql", "machine learning", "deep learning",
    "nlp", "fastapi", "django", "flask", "docker", "kubernetes", "aws", "gcp", "azure",
    "git", "github", "gitlab", "ci/cd", "agile", "scrum", "linux", "bash", "rest api"
}

def extract_text_from_pdf(pdf_bytes: bytes) -> str:
    doc = fitz.open(stream=pdf_bytes, filetype="pdf")
    text = ""
    for page in doc:
        text += page.get_text()
    return text

def extract_skills(text: str) -> list[str]:
    doc = nlp(text.lower())
    found_skills = set()
    
    # Simple keyword matching using a predefined set for demonstration
    for token in doc:
        if token.text in TECH_SKILLS_DB:
            found_skills.add(token.text)
            
    # Also check multi-word skills
    for skill in TECH_SKILLS_DB:
        if " " in skill and skill in text.lower():
            found_skills.add(skill)
            
    return list(found_skills)

def calculate_ats_score(resume_skills: list[str], job_description_skills: list[str]) -> dict:
    resume_skills_set = set(resume_skills)
    job_skills_set = set(job_description_skills)
    
    if not job_skills_set:
        return {"score": 0.0, "matched_skills": [], "missing_skills": []}
        
    matched = resume_skills_set.intersection(job_skills_set)
    missing = job_skills_set.difference(resume_skills_set)
    
    score = (len(matched) / len(job_skills_set)) * 100
    return {
        "score": round(score, 2),
        "matched_skills": list(matched),
        "missing_skills": list(missing)
    }

def recommend_jobs(resume_text: str, job_listings: list[dict]) -> list[dict]:
    # Using sentence transformers for semantic search
    resume_embedding = model.encode(resume_text, convert_to_tensor=True)
    
    results = []
    for job in job_listings:
        job_embedding = model.encode(job["description"], convert_to_tensor=True)
        similarity = util.pytorch_cos_sim(resume_embedding, job_embedding).item()
        results.append({
            "id": job["id"],
            "title": job["title"],
            "company": job["company"],
            "description": job["description"],
            "similarity_score": round(similarity * 100, 2)
        })
        
    # Sort by similarity score descending
    results.sort(key=lambda x: x["similarity_score"], reverse=True)
    return results
