from sqlalchemy import Column, Integer, String, Date
from backend.db import Base

class Slot(Base):
    __tablename__ = "slots"
    
    id = Column(Integer, primary_key=True, index=True)
    date = Column(Date, nullable=False)
    time = Column(String(5), nullable=False)  # HH:MM format
    location = Column(String(255), nullable=False)
    capacity = Column(Integer, nullable=False)
