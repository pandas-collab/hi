from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class SlotBase(BaseModel):
    start_time: datetime
    end_time: datetime
    is_available: bool = True

class SlotCreate(SlotBase):
    pass

class SlotResponse(SlotBase):
    id: int

    class Config:
        orm_mode = True
