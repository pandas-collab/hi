from sqlalchemy.orm import Session
from backend.models.user import User
from backend.schemas.user import UserCreate, UserResponse
from backend.security.password import hash_password
from backend.services.email_service import send_verification_email
from fastapi import HTTPException

class UserService:
    def __init__(self, db: Session):
        self.db = db
    
    def create_user(self, user_data: UserCreate) -> UserResponse:
        # Check if email already exists
        existing_user = self.db.query(User).filter(User.email == user_data.email).first()
        if existing_user:
            raise HTTPException(status_code=400, detail="Email already registered")
        
        # Hash password
        hashed_password = hash_password(user_data.password)
        
        # Create new user
        new_user = User(
            email=user_data.email,
            name=user_data.name,
            hashed_password=hashed_password,
            mobile=user_data.mobile
        )
        
        self.db.add(new_user)
        self.db.commit()
        self.db.refresh(new_user)
        
        # Send verification email
        send_verification_email(user_data.email, "dummy")
        
        return UserResponse(
            id=new_user.id,
            email=new_user.email,
            name=new_user.name,
            mobile=new_user.mobile
        )
