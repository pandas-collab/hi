from sqlalchemy import Boolean, Column, Date, ForeignKey, Integer, String, Time
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from backend.database import Base

class Slot(Base):
    __tablename__ = "slots"
    
    id = Column(Integer, primary_key=True, index=True)
    date = Column(Date, nullable=False, index=True)
    time = Column(Time, nullable=False, index=True)
    location = Column(String(255), nullable=False, index=True)
    capacity = Column(Integer, default=10)
    is_active = Column(Boolean, default=True)
    created_by_admin_id = Column(Integer, ForeignKey("admin_users.id", ondelete="SET NULL"))
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    created_by_admin = relationship("AdminUser", backref="created_slots")
