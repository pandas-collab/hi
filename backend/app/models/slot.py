from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from app.db.database import Base

class Slot(Base):
    __tablename__ = "slots"

    id = Column(Integer, primary_key=True, index=True)
    start_time = Column(DateTime)
    duration = Column(Integer)  # minutes
    is_booked = Column(Integer, default=0)
    booked_by = Column(Integer, ForeignKey("users.id"), nullable=True)
    booked_at = Column(DateTime, nullable=True)
