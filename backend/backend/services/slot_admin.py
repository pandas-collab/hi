from datetime import date
from typing import List, Optional

from sqlalchemy.orm import Session
from sqlalchemy import and_

from backend.models.slot import Slot
from backend.models.admin import AdminUser

def create_slot(db: Session, admin_id: int, *, date: str, time: str, location: str, capacity: int) -> Slot:
    from datetime import datetime
    slot_date = datetime.strptime(date, "%Y-%m-%d").date()
    slot_time = datetime.strptime(time, "%H:%M").time()
    
    db_slot = Slot(
        date=slot_date,
        time=slot_time,
        location=location,
        capacity=capacity,
        created_by_admin_id=admin_id
    )
    db.add(db_slot)
    db.commit()
    db.refresh(db_slot)
    return db_slot

def list_admin_slots(db: Session, *, date_filter: Optional[str] = None, location_filter: Optional[str] = None) -> List[Slot]:
    query = db.query(Slot)
    
    if date_filter:
        from datetime import datetime
        slot_date = datetime.strptime(date_filter, "%Y-%m-%d").date()
        query = query.filter(Slot.date == slot_date)
    
    if location_filter:
        query = query.filter(Slot.location.ilike(f"%{location_filter}%"))
    
    return query.order_by(Slot.date, Slot.time).all()

def update_slot(db: Session, slot_id: int, *, capacity: Optional[int] = None, active: Optional[bool] = None) -> Slot:
    db_slot = db.query(Slot).filter(Slot.id == slot_id).first()
    if not db_slot:
        return None
    
    if capacity is not None:
        db_slot.capacity = capacity
    
    if active is not None:
        db_slot.is_active = active
    
    db.commit()
    db.refresh(db_slot)
    return db_slot

def delete_slot(db: Session, slot_id: int) -> bool:
    db_slot = db.query(Slot).filter(Slot.id == slot_id).first()
    if not db_slot:
        return False
    
    db.delete(db_slot)
    db.commit()
    return True
