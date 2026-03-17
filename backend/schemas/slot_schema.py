from typing import List
from pydantic import BaseModel, Field, validator
from datetime import datetime, date

class SlotCreate(BaseModel):
    date: str  # YYYY-MM-DD
    time: str  # HH:MM
    location: str = Field(..., max_length=255)
    capacity: int = Field(..., ge=1)
    
    @validator('date')
    def validate_date(cls, v):
        try:
            slot_date = datetime.strptime(v, '%Y-%m-%d').date()
            if slot_date < date.today():
                raise ValueError('Cannot create slots for past dates')
            return v
        except ValueError as e:
            if 'Cannot create slots for past dates' in str(e):
                raise e
            raise ValueError('Invalid date format. Use YYYY-MM-DD')
    
    @validator('time')
    def validate_time(cls, v):
        try:
            datetime.strptime(v, '%H:%M')
            return v
        except ValueError:
            raise ValueError('Invalid time format. Use HH:MM')

class SlotUpdate(SlotCreate):
    pass

class SlotOut(BaseModel):
    slotId: int
    date: str
    time: str
    location: str
    capacity: int
    
    class Config:
        orm_mode = True
        allow_population_by_field_name = True
        fields = {'slotId': 'id'}

class SlotsOut(BaseModel):
    slots: List[SlotOut]
