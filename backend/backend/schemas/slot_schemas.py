from pydantic import BaseModel
from datetime import date, time
from typing import List

class AvailableSlotResponse(BaseModel):
    slotId: int
    date: str
    time: str
    location: str
    capacity: int
    available: int
    
    class Config:
        from_attributes = True

class BookingSlotResponse(BaseModel):
    slotId: int
    date: str
    time: str
    location: str
    
    class Config:
        from_attributes = True
