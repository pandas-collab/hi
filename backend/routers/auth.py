from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from backend.db.session import get_db
from backend.schemas.auth import TokenRequest, TokenResponse
from backend.services.user_service import authenticate_user
from backend.security.security import create_access_token
from datetime import timedelta

router = APIRouter(prefix="/api", tags=["auth"])

@router.post("/tokens", response_model=TokenResponse)
def login(data: TokenRequest, db: Session = Depends(get_db)):
    user = authenticate_user(db, data.email, data.password)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = create_access_token({"sub": str(user.id)})
    return {"access_token": token, "token_type": "bearer", "expires_in": 15 * 60}
