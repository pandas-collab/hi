from sqlalchemy import Column, Integer, ForeignKey, Boolean, DateTime, String
from sqlalchemy.orm import relationship
from datetime import datetime
from db.base import Base

class Booking(Base):
    __tablename__ = "bookings"
    
    id = Column(Integer, primary_key=True, index=True)
    slot_id = Column(Integer, ForeignKey("slots.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    status = Column(String(20), default="booked")
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    slot = relationship("Slot", back_populates="bookings")
    user = relationship("User", back_populates="bookings")
