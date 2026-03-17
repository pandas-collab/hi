from pydantic import BaseModel, Field
from typing import Optional

class SlotCreateRequest(BaseModel):
    date: str = Field(..., example="2024-03-15")
    time: str = Field(..., example="14:00")
    location: str = Field(..., example="Conference Room A")
    capacity: int = Field(..., gt=0, example=20)

class SlotResponse(BaseModel):
    slotId: int
    date: str
    time: str
    location: str
    capacity: int
    available: int
    status: str = "active"

    class Config:
        from_attributes = True

class SlotUpdateRequest(BaseModel):
    date: Optional[str] = None
    time: Optional[str] = None
    location: Optional[str] = None
    capacity: Optional[int] = Field(None, gt=0)
