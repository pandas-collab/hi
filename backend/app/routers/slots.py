from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.models.slot import Slot
from app.db.database import get_db
from app.schemas.slot import SlotCreate, SlotResponse

router = APIRouter(prefix="/slots", tags=["slots"])

@router.get("/", response_model=List[SlotResponse])
def get_available_slots(db: Session = Depends(get_db)):
    slots = db.query(Slot).filter(Slot.is_available == True).all()
    return slots

@router.post("/", response_model=SlotResponse)
def create_slot(slot: SlotCreate, db: Session = Depends(get_db)):
    db_slot = Slot(**slot.dict())
    db.add(db_slot)
    db.commit()
    db.refresh(db_slot)
    return db_slot
