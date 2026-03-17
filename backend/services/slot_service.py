from sqlalchemy.orm import Session
from backend.models.slot import Slot
from backend.schemas.slot_schema import SlotCreate, SlotUpdate

def create_slot(db: Session, slot_data: SlotCreate) -> Slot:
    slot = Slot(
        date=slot_data.date,
        time=slot_data.time,
        location=slot_data.location,
        capacity=slot_data.capacity
    )
    db.add(slot)
    db.commit()
    db.refresh(slot)
    return slot

def get_slots(db: Session) -> list[Slot]:
    return db.query(Slot).all()

def get_slot(db: Session, slot_id: int) -> Slot | None:
    return db.query(Slot).filter(Slot.id == slot_id).first()

def update_slot(db: Session, slot_id: int, slot_data: SlotUpdate) -> Slot | None:
    slot = get_slot(db, slot_id)
    if not slot:
        return None
    
    slot.date = slot_data.date
    slot.time = slot_data.time
    slot.location = slot_data.location
    slot.capacity = slot_data.capacity
    
    db.commit()
    db.refresh(slot)
    return slot

def delete_slot(db: Session, slot_id: int) -> bool:
    slot = get_slot(db, slot_id)
    if not slot:
        return False
    
    db.delete(slot)
    db.commit()
    return True
