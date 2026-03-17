from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from backend.db.session import get_db
from backend.models.user import User
from backend.schemas.user import UserCreate, UserUpdate, UserOut
from backend.services.user_service import create_user, request_password_reset, reset_password
from backend.security.security import oauth2_scheme, verify_token, get_password_hash

router = APIRouter(prefix="/api", tags=["users"])

def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)) -> User:
    payload = verify_token(token.credentials)
    uid = int(payload.get("sub"))
    user = db.query(User).get(uid)
    if not user:
        raise HTTPException(status_code=401, detail="User not found")
    return user

@router.post("/users", response_model=UserOut, status_code=201)
def register(u: UserCreate, db: Session = Depends(get_db)):
    if db.query(User).filter(User.email == u.email).first():
        raise HTTPException(status_code=400, detail="Email exists")
    return create_user(db, u)

@router.get("/users/me", response_model=UserOut)
def me(current: User = Depends(get_current_user)):
    return current

@router.patch("/users/me", response_model=UserOut)
def update_me(
        update: UserUpdate,
        current: User = Depends(get_current_user),
        db: Session = Depends(get_db)
):
    if update.name is not None:
        current.name = update.name
    if update.mobile is not None:
        current.mobile = update.mobile
    if update.password is not None:
        current.hashed_password = get_password_hash(update.password)
    db.commit()
    db.refresh(current)
    return current

@router.post("/password-reset/request")
def req_reset(payload: dict, db: Session = Depends(get_db)):
    request_password_reset(db, payload["email"])
    return {"msg": "email sent"}

@router.post("/password-reset/reset")
def do_reset(payload: dict, db: Session = Depends(get_db)):
    reset_password(db, payload["token"], payload["new_password"])
    return {"msg": "password updated"}
