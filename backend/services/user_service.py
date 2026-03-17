from sqlalchemy.orm import Session
from backend.models.user import User
from backend.security.security import get_password_hash, verify_password
from backend.services.email import send_email
import secrets

def create_user(db: Session, user_in) -> User:
    hashed = get_password_hash(user_in.password)
    user = User(
        email=user_in.email,
        name=user_in.name,
        mobile=user_in.mobile,
        hashed_password=hashed,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    send_email(
        recipients=[user.email],
        subject="Welcome",
        body_html=f"<p>Hi {user.name}, welcome!</p>"
    )
    return user

def authenticate_user(db: Session, email: str, password: str) -> User | None:
    user = db.query(User).filter(User.email == email).first()
    if not user:
        return None
    if not verify_password(password, user.hashed_password):
        return None
    return user

def request_password_reset(db: Session, email: str):
    user = db.query(User).filter(User.email == email).first()
    if not user:
        return  # keep silent
    token = secrets.token_urlsafe(32)
    # NOT storing token in DB for MVP
    reset_link = f"http://localhost:5173/reset-password?token={token}"
    send_email(
        recipients=[user.email],
        subject="Password reset",
        body_html=f"<p>Click <a href='{reset_link}'>here</a> to reset.</p>"
    )

def reset_password(db: Session, token: str, new_password: str):
    # Placeholder implementation
    user = db.query(User).first()
    user.hashed_password = get_password_hash(new_password)
    db.commit()
