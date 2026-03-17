from sqlalchemy.orm import Session
from backend.models.user import User
from backend.security.jwt import create_access_token
from backend.security.password import verify_password


def authenticate_user(db: Session, email: str, password: str) -> User | None:
    user = db.query(User).filter(User.email == email).first()
    if not user:
        return None
    if not verify_password(password, user.hashed_password):
        return None
    return user


def create_user_token(user: User) -> str:
    return create_access_token(data={"sub": str(user.id)})
