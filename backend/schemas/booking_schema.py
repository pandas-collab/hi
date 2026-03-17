from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class BookingSchema(BaseModel):
    id: int
    user_id: int
    slot_id: int
    booking_time: datetime
    status: str
    
    class Config:
        from_attributes = True

class BookingCreate(BaseModel):
    slot_id: int

class BookingResponse(BaseModel):
    id: int
    user_id: int
    slot_id: int
    booking_time: datetime
    status: str
    slot_date: Optional[datetime] = None
    slot_start_time: Optional[str] = None
    slot_end_time: Optional[str] = None

class BookingCancel(BaseModel):
    booking_id: int
