from pydantic import BaseModel
from datetime import datetime

class BookingCreate(BaseModel):
    slot_id: int
    
class BookingCancel(BaseModel):
    slot_id: int
    
class BookingResponse(BaseModel):
    id: int
    slot_id: int
    user_id: int
    booked_at: datetime
    status: str
    
    class Config:
        orm_mode = True
