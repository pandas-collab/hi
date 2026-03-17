from sqlalchemy.orm import Session
from ..models.booking import Booking, BookingStatus
from ..services.slot_service import SlotService
from sqlalchemy import and_

class BookingService:
    def __init__(self, db: Session):
        self.db = db
        self.slot_service = SlotService(db)
        
    def create_booking(self, user_id: int, slot_id: int):
        # Check if user already has a booking for this slot or any active booking
        existing_booking = self.db.query(Booking).filter(
            and_(
                Booking.user_id == user_id,
                Booking.status == BookingStatus.BOOKED
            )
        ).first()
        
        if existing_booking:
            raise ValueError("User already has an active booking")
            
        # Check slot availability
        slot = self.slot_service.get_slot_by_id(slot_id)
        if not slot:
            raise ValueError("Slot not found")
            
        available = slot.capacity - slot.booked_count
        if available <= 0:
            raise ValueError("Slot is fully booked")
            
        # Create booking
        booking = Booking(
            slot_id=slot_id,
            user_id=user_id,
            status=BookingStatus.BOOKED
        )
        
        self.db.add(booking)
        self.db.commit()
        self.db.refresh(booking)
        
        # Update slot booked count
        self.slot_service.increment_booked_count(slot_id)
        
        return booking
        
    def get_user_bookings(self, user_id: int):
        return self.db.query(Booking).filter(
            Booking.user_id == user_id
        ).all()
        
    def get_booking_by_id(self, booking_id: int, user_id: int = None):
        query = self.db.query(Booking).filter(Booking.booking_id == booking_id)
        if user_id:
            query = query.filter(Booking.user_id == user_id)
        return query.first()
        
    def cancel_booking(self, booking_id: int, user_id: int):
        booking = self.get_booking_by_id(booking_id, user_id)
        if not booking:
            raise ValueError("Booking not found")
            
        if booking.status == BookingStatus.CANCELLED:
            raise ValueError("Booking already cancelled")
            
        booking.status = BookingStatus.CANCELLED
        self.db.commit()
        
        # Decrement slot count
        self.slot_service.decrement_booked_count(booking.slot_id)
        
        return True
