from fastapi import APIRouter, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.models.slot import Slot
from app.database import get_db
from fastapi import Depends

router = APIRouter(prefix="/api/slots", tags=["slots"])

@router.get("/available")
async def get_available_slots(db: Session = Depends(get_db)):
    slots = db.query(Slot).filter(Slot.available == True).all()
    return slots
