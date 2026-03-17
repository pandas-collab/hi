from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select
from sqlalchemy.exc import DBAPIError
from models.appointments import Appointment
from database import get_db
from pydantic import BaseModel
import datetime

router = APIRouter(prefix="/api/slots", tags=["slots"])

class SlotUpdate(BaseModel):
    slots_to_book: int
    version_id: int

@router.get("/")
async def get_available_slots(db: Session = Depends(get_db)):
    today = datetime.date.today()
    slots = db.query(Appointment).filter(
        Appointment.date >= today,
        Appointment.available_slots > 0
    ).all()
    return [{"id": s.id, "date": s.date, "location": s.location, "slots": s.available_slots} for s in slots]

@router.put("/{slot_id}/book")
async def book_slot(slot_id: int, update: SlotUpdate, db: Session = Depends(get_db)):
    appointment = db.query(Appointment).filter(Appointment.id == slot_id).first()
    if not appointment:
        raise HTTPException(status_code=404, detail="Slot not found")
    
    if update.slots_to_book > appointment.available_slots:
        raise HTTPException(status_code=400, detail="Not enough slots available")
    
    if update.version_id != appointment.version_id:
        raise HTTPException(status_code=409, detail="Slot has been updated by another user")
    
    appointment.available_slots -= update.slots_to_book
    appointment.version_id += 1
    
    try:
        db.commit()
        return {"success": True, "remaining_slots": appointment.available_slots}
    except DBAPIError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Failed to book slot")
