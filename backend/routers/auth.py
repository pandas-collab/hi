from datetime import datetime, timedelta
from typing import Optional
from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session
import secrets

from backend.db.base import get_db
from backend.models.user import User
from backend.schemas.auth import RegisterRequest, LoginRequest, TokenResponse, UserResponse
from backend.security.password import get_password_hash, verify_password
from backend.security.jwt import create_access_token

router = APIRouter()

def email_exists(db: Session, email: str) -> bool:
    return db.query(User).filter(User.email == email).first() is not None

def get_user_by_email(db: Session, email: str) -> Optional[User]:
    return db.query(User).filter(User.email == email).first()

@router.post("/api/users", response_model=UserResponse, status_code=201)
async def register_user(user_data: RegisterRequest, db: Session = Depends(get_db)):
    if email_exists(db, user_data.email):
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )
    
    hashed_password = get_password_hash(user_data.password)
    
    new_user = User(
        name=user_data.name,
        email=user_data.email,
        hashed_password=hashed_password,
        mobile=user_data.mobile
    )
    
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    return UserResponse(
        id=new_user.id,
        email=new_user.email,
        name=new_user.name,
        mobile=new_user.mobile
    )

@router.post("/api/tokens", response_model=TokenResponse)
async def login_user(login_data: LoginRequest, db: Session = Depends(get_db)):
    user = get_user_by_email(db, login_data.email)
    if not user or not verify_password(login_data.password, user.hashed_password):
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )
    
    access_token = create_access_token(data={"sub": user.email})
    return TokenResponse(
        access_token=access_token,
        token_type="bearer",
        expires_in=3600
    )

@router.post("/api/password-reset/request", status_code=200)
async def request_password_reset(email_data: dict, db: Session = Depends(get_db)):
    # Find user but don't reveal existence
    user = get_user_by_email(db, email_data.get("email"))
    if user:
        # Generate reset token
        reset_token = secrets.token_urlsafe(32)
        user.reset_token = reset_token
        user.reset_token_expires = datetime.utcnow() + timedelta(hours=24)
        db.commit()
    
    return {"msg": "email sent"}

@router.post("/api/password-reset/reset", status_code=200)
async def reset_password(reset_data: dict, db: Session = Depends(get_db)):
    token = reset_data.get("token")
    new_password = reset_data.get("new_password")
    
    if not token or not new_password:
        raise HTTPException(status_code=400, detail="Invalid request")
    
    user = db.query(User).filter(
        User.reset_token == token,
        User.reset_token_expires > datetime.utcnow()
    ).first()
    
    if not user:
        raise HTTPException(status_code=400, detail="Invalid or expired token")
    
    user.hashed_password = get_password_hash(new_password)
    user.reset_token = None
    user.reset_token_expires = None
    db.commit()
    
    return {"msg": "password updated"}
