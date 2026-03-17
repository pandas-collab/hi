from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from ..database import get_db
from ..models import admin as admin_models
from ..schemas import admin as admin_schemas

router = APIRouter(prefix="/api/admin", tags=["admin"])

@router.get("/users", response_model=List[admin_schemas.UserAdmin])
async def list_users(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    users = db.query(admin_models.User).offset(skip).limit(limit).all()
    return users
