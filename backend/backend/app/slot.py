from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List
import uuid

from ..database import get_db
from ..models.slot import Slot
from ..models.admin import Admin
from ..security import get_current_admin

router = APIRouter(prefix="/api/admin", tags=["admin"])

class SlotCreate:
    def __init__(self, start_time: str, end_time: str):
        self.start_time = start_time
        self.end_time = end_time

class SlotResponse:
    def __init__(self, id: str, start_time: str, end_time: str, is_booked: bool, version: int):
        self.id = id
        self.start_time = start_time
        self.end_time = end_time
        self.is_booked = is_booked
        self.version = version

@router.post("/slots", response_model=SlotResponse)
async def create_slot(
    slot_data: dict,
    db: Session = Depends(get_db),
    current_admin: Admin = Depends(get_current_admin)
):
    """Create a new appointment slot."""
    slot = Slot(
        id=str(uuid.uuid4()),
        start_time=slot_data["start_time"],
        end_time=slot_data["end_time"],
        is_booked=False,
        version=1
    )
    db.add(slot)
    db.commit()
    db.refresh(slot)
    
    return {
        "id": slot.id,
        "start_time": slot.start_time,
        "end_time": slot.end_time,
        "is_booked": slot.is_booked,
        "version": slot.version
    }

@router.get("/slots", response_model=List[SlotResponse])
async def get_slots(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_admin: Admin = Depends(get_current_admin)
):
    """Retrieve all appointment slots."""
    slots = db.query(Slot).offset(skip).limit(limit).all()
    return [
        {
            "id": slot.id,
            "start_time": slot.start_time,
            "end_time": slot.end_time,
            "is_booked": slot.is_booked,
            "version": slot.version
        }
        for slot in slots
    ]

@router.get("/slots/{slot_id}", response_model=SlotResponse)
async def get_slot(
    slot_id: str,
    db: Session = Depends(get_db),
    current_admin: Admin = Depends(get_current_admin)
):
    """Retrieve a specific appointment slot."""
    slot = db.query(Slot).filter(Slot.id == slot_id).first()
    if not slot:
        raise HTTPException(status_code=404, detail="Slot not found")
    
    return {
        "id": slot.id,
        "start_time": slot.start_time,
        "end_time": slot.end_time,
        "is_booked": slot.is_booked,
        "version": slot.version
    }

@router.put("/slots/{slot_id}", response_model=SlotResponse)
async def update_slot(
    slot_id: str,
    slot_data: dict,
    db: Session = Depends(get_db),
    current_admin: Admin = Depends(get_current_admin)
):
    """Update an appointment slot with optimistic concurrency."""
    slot = db.query(Slot).filter(Slot.id == slot_id).first()
    if not slot:
        raise HTTPException(status_code=404, detail="Slot not found")
    
    # Optimistic concurrency check
    if "version" in slot_data and slot_data["version"] != slot.version:
        raise HTTPException(
            status_code=409,
            detail="Slot has been modified by another process"
        )
    
    # Update fields
    if "start_time" in slot_data:
        slot.start_time = slot_data["start_time"]
    if "end_time" in slot_data:
        slot.end_time = slot_data["end_time"]
    
    # Increment version
    slot.version += 1
    
    db.commit()
    db.refresh(slot)
    
    return {
        "id": slot.id,
        "start_time": slot.start_time,
        "end_time": slot.end_time,
        "is_booked": slot.is_booked,
        "version": slot.version
    }

@router.delete("/slots/{slot_id}")
async def delete_slot(
    slot_id: str,
    db: Session = Depends(get_db),
    current_admin: Admin = Depends(get_current_admin)
):
    """Delete an appointment slot."""
    slot = db.query(Slot).filter(Slot.id == slot_id).first()
    if not slot:
        raise HTTPException(status_code=404, detail="Slot not found")
    
    if slot.is_booked:
        raise HTTPException(status_code=400, detail="Cannot delete booked slot")
    
    db.delete(slot)
    db.commit()
    
    return {"message": "Slot deleted successfully"}
