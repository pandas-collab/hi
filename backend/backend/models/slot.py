from sqlalchemy import Column, String, Boolean, Integer
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Slot(Base):
    __tablename__ = 'slots'
    
    id = Column(String, primary_key=True, index=True)
    start_time = Column(String, nullable=False)
    end_time = Column(String, nullable=False)
    is_booked = Column(Boolean, default=False)
    version = Column(Integer, default=1)
