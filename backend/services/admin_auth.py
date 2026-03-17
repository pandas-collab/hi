from sqlalchemy.orm import Session
from backend.models.admin_user import AdminUser
from backend.security.password import verify_password

def authenticate_admin(db: Session, username: str, password: str) -> AdminUser | None:
    user = db.query(AdminUser).filter(AdminUser.username == username).first()
    if user and verify_password(password, user.password_hash):
        return user
    return None
