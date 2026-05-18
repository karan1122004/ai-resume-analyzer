import os
import requests
import streamlit as st

BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000")
API_URL = f"{BACKEND_URL}/api/v1"

def login(email, password):
    response = requests.post(
        f"{API_URL}/auth/login",
        json={"email": email, "password": password}
    )
    return response

def register(full_name, email, password):
    response = requests.post(
        f"{API_URL}/auth/register",
        json={"full_name": full_name, "email": email, "password": password}
    )
    return response

def upload_resume(token, file_bytes, filename):
    headers = {"Authorization": f"Bearer {token}"}
    files = {"file": (filename, file_bytes, "application/pdf")}
    response = requests.post(f"{API_URL}/resume/upload", headers=headers, files=files)
    return response

def get_resumes(token):
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.get(f"{API_URL}/resume/my-resumes", headers=headers)
    return response

def get_job_recommendations(token, resume_id):
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.get(f"{API_URL}/jobs/recommend/{resume_id}", headers=headers)
    return response

def check_ats_score(token, resume_id, job_description):
    headers = {"Authorization": f"Bearer {token}"}
    payload = {"resume_id": resume_id, "job_description": job_description}
    response = requests.post(f"{API_URL}/resume/ats-score", headers=headers, json=payload)
    return response
