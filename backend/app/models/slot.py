from sqlalchemy import Column, Integer, DateTime, Boolean
from app.database import Base

class Slot(Base):
    __tablename__ = "slots"

    id = Column(Integer, primary_key=True, index=True)
    start_time = Column(DateTime, nullable=False)
    end_time = Column(DateTime, nullable=False)
    available = Column(Boolean, default=True)
