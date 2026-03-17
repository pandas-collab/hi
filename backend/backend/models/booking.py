from sqlalchemy import Column, Integer, ForeignKey, Enum, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from ..database import Base
import enum

class BookingStatus(enum.Enum):
    BOOKED = "booked"
    CANCELLED = "cancelled"

class Booking(Base):
    __tablename__ = "bookings"
    
    booking_id = Column(Integer, primary_key=True, index=True)
    slot_id = Column(Integer, ForeignKey("slots.slot_id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    status = Column(Enum(BookingStatus), default=BookingStatus.BOOKED)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    slot = relationship("Slot", back_populates="bookings")
    user = relationship("User")
