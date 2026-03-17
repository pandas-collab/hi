from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.slot import Slot
from app.services import slot as slot_service
from app.schemas.slot import SlotCreate, SlotUpdate, SlotOut, VersionConflict

router = APIRouter(prefix="/admin/slots", tags=["admin-slots"])

@router.post("", response_model=SlotOut, status_code=status.HTTP_201_CREATED)
def create_slot_api(payload: SlotCreate, db: Session = Depends(get_db)):
    """Admin create new appointment slot."""
    return slot_service.create_slot(db, payload)

@router.get("", response_model=List[SlotOut])
def list_slots_api(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Admin paged listing of all slots."""
    return slot_service.list_slots(db, skip, limit)

@router.get("/{slot_id}", response_model=SlotOut)
def get_slot_api(slot_id: int, db: Session = Depends(get_db)):
    """Admin fetch single slot."""
    slot = slot_service.get_slot(db, slot_id)
    if not slot:
        raise HTTPException(status_code=404, detail="Slot not found")
    return slot

@router.patch("/{slot_id}", response_model=SlotOut)
def update_slot_api(slot_id: int, payload: SlotUpdate, db: Session = Depends(get_db)):
    """Admin update slot with optimistic concurrency."""
    slot = slot_service.get_slot(db, slot_id)
    if not slot:
        raise HTTPException(status_code=404, detail="Slot not found")
    try:
        slot = slot_service.update_slot(db, slot, payload)
    except ValueError:
        raise HTTPException(status_code=409, detail="Version conflict")
    return slot

@router.delete("/{slot_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_slot_api(slot_id: int, db: Session = Depends(get_db)):
    """Admin delete slot."""
    slot = slot_service.get_slot(db, slot_id)
    if not slot:
        raise HTTPException(status_code=404, detail="Slot not found")
    slot_service.delete_slot(db, slot)
