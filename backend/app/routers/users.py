from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from ..database import get_db
from ..models.user import User
from ..security import get_current_user, hash_password

router = APIRouter()

class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    mobile: str

class UserUpdate(BaseModel):
    name: str | None = None
    mobile: str | None = None
    password: str | None = None

@router.get("/users/me", response_model=UserResponse)
def read_current_user(current_user: User = Depends(get_current_user)):
    return {
        "id": current_user.id,
        "name": current_user.name,
        "email": current_user.email,
        "mobile": current_user.mobile or ""
    }

@router.post("/users", response_model=UserResponse)
def create_user(user_data: dict, db: Session = Depends(get_db)):
    # Basic validation
    required_fields = ["email", "name", "password", "mobile"]
    for field in required_fields:
        if field not in user_data or not user_data[field]:
            raise HTTPException(status_code=400, detail=f"{field} is required")
    
    # Check duplicate
    if db.query(User).filter(User.email == user_data["email"]).first():
        raise HTTPException(status_code=400, detail="Email already registered")
    
    user = User(
        email=user_data["email"],
        name=user_data["name"],
        password_hash=hash_password(user_data["password"]),
        mobile=user_data["mobile"]
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    
    return {
        "id": user.id,
        "name": user.name,
        "email": user.email,
        "mobile": user.mobile
    }

@router.patch("/users/me", response_model=UserResponse)
def update_current_user(
    update: UserUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if update.name is not None:
        current_user.name = update.name
    if update.mobile is not None:
        current_user.mobile = update.mobile
    if update.password is not None:
        current_user.password_hash = hash_password(update.password)
    
    db.commit()
    return {
        "id": current_user.id,
        "name": current_user.name,
        "email": current_user.email,
        "mobile": current_user.mobile or ""
    }
