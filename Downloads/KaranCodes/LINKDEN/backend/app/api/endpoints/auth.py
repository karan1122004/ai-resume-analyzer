from fastapi import APIRouter, Depends, HTTPException, status
from app.schemas.user import UserCreate, UserLogin, UserResponse, Token
from app.core.security import get_password_hash, verify_password, create_access_token
from app.services.db import get_database
from typing import Any
import uuid

router = APIRouter()

@router.post("/register", response_model=UserResponse)
async def register(user_in: UserCreate) -> Any:
    db = get_database()
    users_collection = db["users"]
    
    user = await users_collection.find_one({"email": user_in.email})
    if user:
        raise HTTPException(
            status_code=400,
            detail="User with this email already exists.",
        )
    
    user_id = str(uuid.uuid4())
    new_user = {
        "id": user_id,
        "email": user_in.email,
        "hashed_password": get_password_hash(user_in.password),
        "full_name": user_in.full_name,
        "is_active": True,
    }
    
    await users_collection.insert_one(new_user)
    return new_user

@router.post("/login", response_model=Token)
async def login(user_in: UserLogin) -> Any:
    db = get_database()
    users_collection = db["users"]
    
    user = await users_collection.find_one({"email": user_in.email})
    if not user or not verify_password(user_in.password, user["hashed_password"]):
        raise HTTPException(
            status_code=400, detail="Incorrect email or password"
        )
    
    access_token = create_access_token(subject=user["id"])
    return {"access_token": access_token, "token_type": "bearer"}
