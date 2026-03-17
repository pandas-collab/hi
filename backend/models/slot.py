from sqlalchemy import Column, Integer, String, DateTime, Enum
from datetime import datetime
from .base import Base

class Slot(Base):
    __tablename__ = "slots"
    
    id = Column(Integer, primary_key=True, index=True)
    date = Column(String(10), nullable=False)
    time = Column(String(5), nullable=False)
    location = Column(String(128), nullable=False)
    max_capacity = Column(Integer, nullable=False)
    available = Column(Integer, nullable=False)
    status = Column(String(20), default="active", nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
