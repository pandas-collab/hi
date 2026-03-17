from sqlalchemy import Column, Integer, Date, Time, String, Integer
from sqlalchemy.orm import relationship
from ..database import Base

class Slot(Base):
    __tablename__ = "slots"
    
    slot_id = Column(Integer, primary_key=True, index=True)
    date = Column(Date, nullable=False)
    time = Column(Time, nullable=False)
    location = Column(String(255), nullable=False)
    capacity = Column(Integer, nullable=False)
    booked_count = Column(Integer, default=0)
    
    bookings = relationship("Booking", back_populates="slot")
