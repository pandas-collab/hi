from sqlalchemy.orm import Session
from sqlalchemy import and_
from backend.models.slot import Slot
from backend.schemas.slot import SlotCreateRequest, SlotUpdateRequest
from typing import List, Optional

class AdminSlotService:
    @staticmethod
    def create_slot(db: Session, slot_data: SlotCreateRequest) -> Slot:
        slot = Slot(
            date=slot_data.date,
            time=slot_data.time,
            location=slot_data.location,
            max_capacity=slot_data.capacity,
            available=slot_data.capacity
        )
        db.add(slot)
        db.commit()
        db.refresh(slot)
        return slot

    @staticmethod
    def get_slots(db: Session, date: Optional[str] = None, location: Optional[str] = None, skip: int = 0, limit: int = 100) -> List[Slot]:
        query = db.query(Slot)
        
        if date:
            query = query.filter(Slot.date == date)
        if location:
            query = query.filter(Slot.location.ilike(f"%{location}%"))
            
        return query.offset(skip).limit(limit).all()

    @staticmethod
    def update_slot(db: Session, slot_id: int, slot_data: SlotUpdateRequest) -> Optional[Slot]:
        slot = db.query(Slot).filter(Slot.id == slot_id).first()
        if not slot or slot.status == "cancelled":
            return None
            
        if slot_data.date is not None:
            slot.date = slot_data.date
        if slot_data.time is not None:
            slot.time = slot_data.time
        if slot_data.location is not None:
            slot.location = slot_data.location
        if slot_data.capacity is not None:
            max_increase = slot_data.capacity - slot.max_capacity
            slot.max_capacity = slot_data.capacity
            slot.available = max(slot.available + max_increase, 0)
            
        db.commit()
        db.refresh(slot)
        return slot

    @staticmethod
    def delete_slot(db: Session, slot_id: int) -> Optional[Slot]:
        slot = db.query(Slot).filter(Slot.id == slot_id).first()
        if not slot or slot.status == "cancelled":
            return None
            
        slot.status = "cancelled"
        slot.available = 0
        db.commit()
        db.refresh(slot)
        return slot
