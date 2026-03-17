from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from ..database import get_db
from ..models import slot as slot_models
from ..schemas import slot as slot_schemas

router = APIRouter(prefix="/api/slots", tags=["slots"])

@router.get("/", response_model=List[slot_schemas.SlotResponse])
async def get_available_slots(skip: int = 0, limit: int = 50, db: Session = Depends(get_db)):
    slots = db.query(slot_models.Slot).filter(
        slot_models.Slot.is_available == True
    ).offset(skip).limit(limit).all()
    return slots
