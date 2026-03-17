from typing import List, Optional
from sqlalchemy.orm import Session
from backend.models.booking import Booking
from backend.models.slot import Slot
from backend.schemas.booking_schema import BookingResponse
from backend.services.email_service import EmailService
import logging

logger = logging.getLogger(__name__)

class BookingService:
    def __init__(self, db: Session):
        self.db = db
        self.email_service = EmailService()

    def get_user_bookings(self, user_id: int) -> List[BookingResponse]:
        bookings = self.db.query(Booking).filter(
            Booking.user_id == user_id
        ).order_by(Booking.created_at.desc()).all()
        
        return [BookingResponse(
            id=b.id,
            user_id=b.user_id,
            slot_id=b.slot_id,
            status=b.status,
            created_at=b.created_at,
            updated_at=b.updated_at
        ) for b in bookings]

    def cancel_booking(self, booking_id: int, user_id: int) -> bool:
        booking = self.db.query(Booking).filter(
            Booking.id == booking_id,
            Booking.user_id == user_id
        ).first()
        
        if not booking:
            return False
            
        slot = self.db.query(Slot).filter(Slot.id == booking.slot_id).first()
        if slot:
            slot.is_booked = False
            
        booking.status = "cancelled"
        self.db.commit()
        
        try:
            self.email_service.send_cancellation_email(booking.user.email, booking.slot)
        except Exception as e:
            logger.error(f"Failed to send cancellation email: {e}")
            
        return True
