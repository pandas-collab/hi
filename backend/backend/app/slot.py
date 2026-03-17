# Slot management for nested backend structure
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..models import slot as slot_models
from ..database import get_db

router = APIRouter(prefix="/api/v1/slots", tags=["slots"])
