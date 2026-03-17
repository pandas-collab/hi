from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from models.booking import BookingStatus

class BookingBase(BaseModel):
    user_id: int
    slot_id: int
    status: BookingStatus = BookingStatus.booked

class BookingCreate(BookingBase):
    pass

class BookingResponse(BookingBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True
