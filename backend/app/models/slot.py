from sqlalchemy import Column, Integer, String, Date, Time
from sqlalchemy.orm import relationship
from app.database import Base

class Slot(Base):
    __tablename__ = "slots"
    
    id = Column(Integer, primary_key=True, index=True)
    date = Column(Date, nullable=False)
    time = Column(Time, nullable=False)
    location = Column(String(255), nullable=False)
    capacity = Column(Integer, nullable=False, default=1)
    
    bookings = relationship("Booking", back_populates="slot")
