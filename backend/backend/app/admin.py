# Admin functionality for nested backend structure
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..models import admin as admin_models
from ..database import get_db

router = APIRouter(prefix="/api/v1/admin", tags=["admin"])
