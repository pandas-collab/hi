from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models.slot import Slot
from app.schemas.slot import SlotCreate, SlotUpdate

def create_slot(db: Session, obj_in: SlotCreate) -> Slot:
    slot = Slot(**obj_in.dict(), booked=0)
    db.add(slot)
    db.commit()
    db.refresh(slot)
    return slot

def get_slot(db: Session, slot_id: int) -> Slot | None:
    return db.get(Slot, slot_id)

def list_slots(db: Session, skip: int = 0, limit: int = 100) -> list[Slot]:
    res = db.execute(select(Slot).offset(skip).limit(limit)).scalars().all()
    return list(res)

def update_slot(db: Session, db_obj: Slot, obj_in: SlotUpdate) -> Slot:
    data = obj_in.dict(exclude_unset=True)
    if db_obj.version != data.pop("version"):
        raise ValueError("Version mismatch")
    db_obj.version += 1
    for key, value in data.items():
        setattr(db_obj, key, value)
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def delete_slot(db: Session, db_obj: Slot) -> None:
    db.delete(db_obj)
    db.commit()
