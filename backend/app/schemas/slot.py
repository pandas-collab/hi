from datetime import date, time
from typing import Optional, List
from pydantic import BaseModel, Field

class SlotCreate(BaseModel):
    date: date
    time: time
    location: str
    capacity: int = Field(ge=1)

class SlotUpdate(BaseModel):
    date: Optional[date] = None
    time: Optional[time] = None
    location: Optional[str] = None
    capacity: Optional[int] = Field(None, ge=0)
    booked: Optional[int] = Field(None, ge=0)
    version: int  # required for OCC

class SlotOut(BaseModel):
    id: int
    date: date
    time: time
    location: str
    capacity: int
    booked: int

    class Config:
        orm_mode = True

class VersionConflict(BaseModel):
    detail: str
