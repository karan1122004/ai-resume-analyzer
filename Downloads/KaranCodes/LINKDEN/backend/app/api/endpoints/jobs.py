from fastapi import APIRouter, Depends, HTTPException
from app.core.security import get_current_user
from app.services.db import get_database
from app.services.ml_service import recommend_jobs
from app.schemas.resume import JobResponse
from typing import List, Any
import uuid

router = APIRouter()

# Dummy jobs data collection
import asyncio

async def get_or_create_jobs(db):
    jobs_collection = db["jobs"]
    count = await jobs_collection.count_documents({})
    if count == 0:
        sample_jobs = [
            {
                "id": str(uuid.uuid4()),
                "title": "Machine Learning Engineer",
                "company": "TechCorp",
                "description": "Looking for an ML engineer with Python, Machine Learning, and NLP skills. Experience with fastAPI is a plus."
            },
            {
                "id": str(uuid.uuid4()),
                "title": "Backend Python Developer",
                "company": "DataSystems",
                "description": "We need a strong backend engineer proficient in Python, FastAPI, Docker, and Kubernetes. AWS is required."
            },
            {
                "id": str(uuid.uuid4()),
                "title": "Frontend React Developer",
                "company": "WebX",
                "description": "Required frontend developer with strong React, JavaScript, HTML, and CSS skills. You will work on an Agile team."
            }
        ]
        await jobs_collection.insert_many(sample_jobs)
    return await jobs_collection.find().to_list(length=100)

@router.get("/recommend/{resume_id}", response_model=List[JobResponse])
async def get_job_recommendations(
    resume_id: str,
    current_user_id: str = Depends(get_current_user)
) -> Any:
    db = get_database()
    resumes_collection = db["resumes"]
    
    resume = await resumes_collection.find_one({"id": resume_id, "user_id": current_user_id})
    if not resume:
        raise HTTPException(status_code=404, detail="Resume not found")
        
    jobs = await get_or_create_jobs(db)
    
    # Remove _id for JSON serialization and prepare list
    job_list = []
    for job in jobs:
        job.pop("_id", None)
        job_list.append(job)
        
    recommendations = recommend_jobs(resume["text"], job_list)
    return recommendations
