from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
import os
from backend.security.jwt import create_access_token

router = APIRouter(prefix="/api/admin", tags=["admin"])

class AdminLoginRequest(BaseModel):
    username: str = Field(min_length=1)
    password: str = Field(min_length=8)

class AdminLoginResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_in: int

@router.post("/login", response_model=AdminLoginResponse)
def admin_login(req: AdminLoginRequest):
    username = req.username.strip()
    password = req.password.strip()
    if not username or not password:
        raise HTTPException(status_code=400, detail="Invalid input")
    
    admin_username = os.getenv("ADMIN_USERNAME")
    admin_password = os.getenv("ADMIN_PASSWORD")
    
    if username != admin_username or password != admin_password:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    
    token = create_access_token(data={"sub": username}, expires_delta=3600)
    return AdminLoginResponse(access_token=token)
