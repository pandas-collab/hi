from sqlalchemy.orm import Session
from app.models.slot import Slot
from app.models.booking import Booking
from app.services.email_service import EmailService

class SlotService:
    @staticmethod
    def get_available_slots(db: Session, date=None, location=None):
        query = db.query(Slot)
        
        if date:
            query = query.filter(Slot.date == date)
        if location:
            query = query.filter(Slot.location.ilike(f"%{location}%"))
            
        return query.all()
    
    @staticmethod
    def book_slot(db: Session, user_id: int, slot_id: int):
        slot = db.query(Slot).filter(Slot.id == slot_id).first()
        
        if not slot:
            raise ValueError("Slot not found")
            
        # Count existing bookings
        booked = db.query(Booking).filter(
            Booking.slot_id == slot_id,
            Booking.status == "booked"
        ).count()
        
        if booked >= slot.capacity:
            raise ValueError("Slot full")
            
        booking = Booking(user_id=user_id, slot_id=slot_id)
        db.add(booking)
        db.commit()
        db.refresh(booking)
        
        # Send confirmation email
        EmailService.send_booking_confirmation(
            "user@example.com",  # In real app, get from user object
            {
                "booking_id": booking.id,
                "date": str(slot.date),
                "time": str(slot.time),
                "location": slot.location
            }
        )
        
        return booking
    
    @staticmethod
    def get_user_bookings(db: Session, user_id: int):
        return db.query(Booking).filter(Booking.user_id == user_id).all()
