from pydantic import BaseModel
from datetime import date
from typing import Optional

class SlotBase(BaseModel):
    date: date
    location: str
    available_slots: int = 0

class SlotCreate(SlotBase):
    pass

class SlotUpdate(BaseModel):
    date: Optional[date] = None
    location: Optional[str] = None
    available_slots: Optional[int] = None

class SlotResponse(SlotBase):
    id: int
    version_id: int
    
    class Config:
        from_attributes = True
