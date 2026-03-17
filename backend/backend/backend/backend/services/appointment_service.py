from sqlalchemy.orm import Session
from backend.backend.backend.backend.models.booking import Booking, BookingStatus
from backend.backend.backend.backend.database import SessionLocal

class AppointmentService:
    @staticmethod
    def list_user_bookings(user_id: int):
        db: Session = SessionLocal()
        bookings = (
            db.query(Booking)
            .filter(Booking.user_id == user_id)
            .order_by(Booking.date.desc(), Booking.time.desc())
            .all()
        )
        db.close()
        return bookings

    @staticmethod
    def cancel_booking(booking_id: int, user_id: int):
        db: Session = SessionLocal()
        booking = (
            db.query(Booking)
            .filter(Booking.id == booking_id, Booking.user_id == user_id)
            .first()
        )
        if not booking:
            db.close()
            return None
        booking.status = BookingStatus.cancelled
        db.add(booking)
        db.commit()
        db.refresh(booking)
        db.close()
        return booking
