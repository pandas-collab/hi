from pydantic import BaseModel
from datetime import datetime

class SlotCreate(BaseModel):
    start_time: datetime
    end_time: datetime

class SlotOut(BaseModel):
    id: int
    start_time: datetime
    end_time: datetime
    booked: bool

    class Config:
        orm_mode = True
