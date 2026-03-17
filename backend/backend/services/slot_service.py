from sqlalchemy.orm import Session
from datetime import date
from ..models.slot import Slot
from ..models.booking import Booking, BookingStatus
from sqlalchemy import func

class SlotService:
    def __init__(self, db: Session):
        self.db = db
        
    def get_available_slots(self, date_filter: date = None, location: str = None):
        query = self.db.query(Slot)
        
        if date_filter:
            query = query.filter(Slot.date == date_filter)
        if location:
            query = query.filter(Slot.location.ilike(f"%{location}%"))
            
        slots = query.all()
        
        available_slots = []
        for slot in slots:
            available = slot.capacity - slot.booked_count
            if available > 0:
                available_slots.append({
                    "slotId": slot.slot_id,
                    "date": str(slot.date),
                    "time": str(slot.time),
                    "location": slot.location,
                    "capacity": slot.capacity,
                    "available": available
                })
                
        return available_slots
        
    def get_slot_by_id(self, slot_id: int):
        return self.db.query(Slot).filter(Slot.slot_id == slot_id).first()
        
    def increment_booked_count(self, slot_id: int):
        slot = self.get_slot_by_id(slot_id)
        if slot:
            slot.booked_count += 1
            self.db.commit()
            return True
        return False
        
    def decrement_booked_count(self, slot_id: int):
        slot = self.get_slot_by_id(slot_id)
        if slot:
            slot.booked_count -= 1
            self.db.commit()
            return True
        return False
