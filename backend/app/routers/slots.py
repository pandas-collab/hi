from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..models.slot import Slot
from ..schemas.slot import SlotCreate, SlotOut

router = APIRouter(prefix="/api/slots", tags=["slots"])

@router.get("/", response_model=list[SlotOut])
def list_available(db: Session = Depends(get_db)):
    return db.query(Slot).filter(Slot.booked == False).all()

@router.post("/{slot_id}/book", response_model=SlotOut)
def book_slot(slot_id: int, db: Session = Depends(get_db)):
    slot = db.query(Slot).filter(Slot.id == slot_id, Slot.booked == False).first()
    if not slot:
        raise HTTPException(status_code=404, detail="Slot not available")
    slot.booked = True
    db.commit()
    db.refresh(slot)
    return slot
