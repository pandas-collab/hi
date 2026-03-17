from sqlalchemy.orm import Session
from typing import Optional
from datetime import datetime

from .models.slot import Slot
from .models.user import User
from .email_service import send_booking_email

class BookingService:
    def __init__(self, db: Session):
        self.db = db
    
    def get_user_bookings(self, user_id: int):
        return self.db.query(Slot).filter(
            Slot.is_booked == True,
            Slot.booked_user_id == user_id
        ).order_by(Slot.start_time.desc()).all()
    
    def cancel_booking(self, user_id: int, slot_id: int) -> bool:
        slot = self.db.query(Slot).filter(
            Slot.id == slot_id,
            Slot.is_booked == True,
            Slot.booked_user_id == user_id
        ).first()
        
        if not slot:
            return False
        
        slot.is_booked = False
        slot.booked_user_id = None
        slot.updated_at = datetime.utcnow()
        
        user = self.db.query(User).filter(User.id == user_id).first()
        self.db.commit()
        
        # Send cancellation email
        send_booking_email("cancelled", user.email, slot.title, slot.start_time)
        
        return True
