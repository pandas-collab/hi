from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from backend.database import get_db
from backend.auth import router as auth_router

router = APIRouter(prefix="/api")

router.include_router(auth_router, prefix="/auth", tags=["authentication"])
