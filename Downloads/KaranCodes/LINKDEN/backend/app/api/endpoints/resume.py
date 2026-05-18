from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from app.core.security import get_current_user
from app.services.db import get_database
from app.services.ml_service import extract_text_from_pdf, extract_skills, calculate_ats_score
from app.schemas.resume import ResumeUploadResponse, ATSScoreResponse
import uuid
from typing import Any
from pydantic import BaseModel

router = APIRouter()

@router.post("/upload", response_model=ResumeUploadResponse)
async def upload_resume(
    file: UploadFile = File(...),
    current_user_id: str = Depends(get_current_user)
) -> Any:
    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported")
        
    contents = await file.read()
    try:
        text = extract_text_from_pdf(contents)
    except Exception as e:
        raise HTTPException(status_code=500, detail="Failed to parse PDF")
        
    skills = extract_skills(text)
    
    db = get_database()
    resumes_collection = db["resumes"]
    
    resume_id = str(uuid.uuid4())
    resume_data = {
        "id": resume_id,
        "user_id": current_user_id,
        "filename": file.filename,
        "text": text,
        "extracted_skills": skills
    }
    
    await resumes_collection.insert_one(resume_data)
    
    return {
        "id": resume_id,
        "filename": file.filename,
        "extracted_text": text
    }

class ATSRequest(BaseModel):
    resume_id: str
    job_description: str

@router.post("/ats-score", response_model=ATSScoreResponse)
async def check_ats_score(
    req: ATSRequest,
    current_user_id: str = Depends(get_current_user)
) -> Any:
    db = get_database()
    resumes_collection = db["resumes"]
    
    resume = await resumes_collection.find_one({"id": req.resume_id, "user_id": current_user_id})
    if not resume:
        raise HTTPException(status_code=404, detail="Resume not found")
        
    job_skills = extract_skills(req.job_description) # Simple extraction for JD
    ats_result = calculate_ats_score(resume["extracted_skills"], job_skills)
    
    return ats_result

@router.get("/my-resumes")
async def get_my_resumes(current_user_id: str = Depends(get_current_user)):
    db = get_database()
    resumes_collection = db["resumes"]
    cursor = resumes_collection.find({"user_id": current_user_id})
    resumes = await cursor.to_list(length=100)
    
    # filter out _id
    for r in resumes:
        r.pop("_id", None)
    return resumes
