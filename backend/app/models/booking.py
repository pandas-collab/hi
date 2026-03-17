from sqlalchemy import Column, Integer, ForeignKey, String, Date, Time
from sqlalchemy.orm import relationship
from app.database import Base

class Booking(Base):
    __tablename__ = "bookings"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    slot_id = Column(Integer, ForeignKey("slots.id"), nullable=False)
    status = Column(String(20), default="booked")
    
    slot = relationship("Slot", back_populates="bookings")
    user = relationship("User")
