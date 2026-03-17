from sqlalchemy import Column, Integer, Date, Time, String
from sqlalchemy import Column, Integer, Date, Time, String
from backend.database import Base

class AppointmentSlot(Base):
    __tablename__ = "appointment_slots"
    
    id = Column(Integer, primary_key=True, index=True)
    date = Column(Date, nullable=False)
    time = Column(Time, nullable=False)
    location = Column(String(255), nullable=False)
    capacity = Column(Integer, default=1)
