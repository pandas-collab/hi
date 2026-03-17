from pydantic import BaseModel
from typing import List
from datetime import datetime

class BookingCreateRequest(BaseModel):
    slotId: int

class BookingCreateResponse(BaseModel):
    bookingId: int
    slotId: int
    date: str
    time: str
    location: str
    
class BookingListResponse(BaseModel):
    bookingId: int
    slotId: int
    date: str
    time: str
    location: str
    status: str
    
    class Config:
        from_attributes = True

class BookingConfirmationResponse(BaseModel):
    bookingId: int
    slotId: int
    date: str
    time: str
    location: str
    status: str
