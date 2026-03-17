from sqlalchemy import Column, Integer, String, ForeignKey, Enum, DateTime
from sqlalchemy.orm import relationship
from backend.backend.backend.backend.database import Base
import enum
import datetime

class BookingStatus(str, enum.Enum):
    booked = "booked"
    cancelled = "cancelled"

class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    slot_id = Column(Integer, ForeignKey("slots.id"), nullable=False)
    date = Column(String, nullable=False)
    time = Column(String, nullable=False)
    location = Column(String, nullable=False)
    status = Column(Enum(BookingStatus), default=BookingStatus.booked)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    user = relationship("User")
    slot = relationship("Slot")
