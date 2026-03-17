from pydantic import BaseModel
from datetime import datetime

class BookingBase(BaseModel):
    slot_id: int

class BookingCreate(BookingBase):
    pass

class BookingResponse(BookingBase):
    id: int
    user_id: int
    status: str
    created_at: datetime

    class Config:
        orm_mode = True
