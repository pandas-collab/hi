from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from ..database import Base
from datetime import datetime

class Booking(Base):
    __tablename__ = "bookings"
    
    id = Column(Integer, primary_key=True, index=True)
    slot_id = Column(Integer, ForeignKey("slots.id"))
    user_id = Column(Integer, ForeignKey("users.id"))
    booked_at = Column(DateTime, default=datetime.utcnow)
    is_cancelled = Column(Boolean, default=False)
    
    user = relationship("User", back_populates="bookings")
    slot = relationship("Slot", back_populates="bookings")
