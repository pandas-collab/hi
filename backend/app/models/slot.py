from sqlalchemy import Column, Integer, String, Date, Time, CheckConstraint
from sqlalchemy.orm import validates
from app.db.session import Base

class Slot(Base):
    __tablename__ = "slots"

    id = Column(Integer, primary_key=True, index=True)
    date = Column(Date, nullable=False)
    time = Column(Time, nullable=False)
    location = Column(String, nullable=False)
    capacity = Column(Integer, nullable=False, default=0)
    booked = Column(Integer, nullable=False, default=0)
    version = Column(Integer, nullable=False, default=1)  # optimistic locking

    __table_args__ = (
        CheckConstraint("capacity >= 0", name="capacity_positive"),
        CheckConstraint("booked >= 0", name="booked_positive"),
        CheckConstraint("booked <= capacity", name="booked_lte_capacity"),
    )

    @validates('capacity', 'booked')
    def validate_positive(self, key, value):
        assert value >= 0, f"{key} must be non-negative"
        return value
