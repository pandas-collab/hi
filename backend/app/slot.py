from typing import Optional, List
from sqlalchemy.orm import Session
from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    Header,
    Query,
    status,
)
from pydantic import BaseModel, Field, validator
from datetime import date
from sqlalchemy import select, func
from backend.db.database import get_db
from backend.models.slot import Slot
from backend.security import get_current_admin

router = APIRouter(prefix="/api/admin/slots", tags=["admin-slots"])

# Pydantic models
class SlotCreate(BaseModel):
    date: date
    time: str
    location: str
    capacity: int = Field(..., ge=1)

class SlotUpdate(BaseModel):
    date: Optional[date] = None
    time: Optional[str] = None
    location: Optional[str] = None
    capacity: Optional[int] = Field(None, ge=1)

class SlotResponse(BaseModel):
    slotId: int
    date: str
    time: str
    location: str
    capacity: int
    available: int
    version: int

    class Config:
        orm_mode = True

class PaginatedSlots(BaseModel):
    items: List[SlotResponse]
    total: int

def calculate_available(slot: Slot, db: Session) -> int:
    """Calculate available slots by counting confirmed bookings."""
    from backend.models.booking import Booking
    booked_count = db.query(func.count(Booking.id)).filter(
        Booking.slot_id == slot.id,
        Booking.status == 'booked'
    ).scalar()
    return max(0, slot.capacity - (booked_count or 0))

# Create slot
@router.post("", status_code=status.HTTP_201_CREATED, response_model=SlotResponse)
def create_slot(
    body: SlotCreate,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin),
):
    new_slot = Slot(
        date=body.date,
        time=body.time,
        location=body.location,
        capacity=body.capacity,
    )
    db.add(new_slot)
    db.commit()
    db.refresh(new_slot)
    
    return SlotResponse(
        slotId=new_slot.id,
        date=new_slot.date.isoformat(),
        time=new_slot.time,
        location=new_slot.location,
        capacity=new_slot.capacity,
        available=calculate_available(new_slot, db),
        version=new_slot.version,
    )

# Read single slot
@router.get("/{slot_id}", response_model=SlotResponse)
def read_slot(
    slot_id: int,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin),
):
    slot = db.get(Slot, slot_id)
    if not slot:
        raise HTTPException(status_code=404, detail="slot not found")
    
    return SlotResponse(
        slotId=slot.id,
        date=slot.date.isoformat(),
        time=slot.time,
        location=slot.location,
        capacity=slot.capacity,
        available=calculate_available(slot, db),
        version=slot.version,
    )

# List slots
@router.get("", response_model=PaginatedSlots)
def list_slots(
    date_filter: Optional[date] = Query(None, description="Filter by date (ISO format)"),
    location: Optional[str] = Query(None, description="Filter by location (contains)"),
    page: int = Query(1, ge=1, description="Page number"),
    size: int = Query(20, ge=1, le=100, description="Page size"),
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin),
):
    offset = (page - 1) * size
    
    stmt = select(Slot).order_by(Slot.date, Slot.time)
    
    if date_filter:
        stmt = stmt.where(Slot.date == date_filter)
    if location:
        stmt = stmt.where(func.lower(Slot.location).contains(location.lower()))
    
    # Count total
    count_stmt = select(func.count(Slot.id))
    if date_filter:
        count_stmt = count_stmt.where(Slot.date == date_filter)
    if location:
        count_stmt = count_stmt.where(func.lower(Slot.location).contains(location.lower()))
    
    total = db.execute(count_stmt).scalar()
    
    # Get page
    stmt = stmt.offset(offset).limit(size)
    slots = db.execute(stmt).scalars().all()
    
    items = [
        SlotResponse(
            slotId=slot.id,
            date=slot.date.isoformat(),
            time=slot.time,
            location=slot.location,
            capacity=slot.capacity,
            available=calculate_available(slot, db),
            version=slot.version,
        )
        for slot in slots
    ]
    
    return PaginatedSlots(items=items, total=total)

# Update slot
@router.patch("/{slot_id}", response_model=SlotResponse)
def update_slot(
    slot_id: int,
    body: SlotUpdate,
    if_match: Optional[str] = Header(None, alias="If-Match"),
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin),
):
    slot = db.get(Slot, slot_id)
    if not slot:
        raise HTTPException(status_code=404, detail="slot not found")
    
    if if_match is None or int(if_match) != slot.version:
        raise HTTPException(status_code=409, detail="slot changed")
    
    update_data = body.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(slot, field, value)
    
    slot.version += 1
    
    db.commit()
    db.refresh(slot)
    
    return SlotResponse(
        slotId=slot.id,
        date=slot.date.isoformat(),
        time=slot.time,
        location=slot.location,
        capacity=slot.capacity,
        available=calculate_available(slot, db),
        version=slot.version,
    )

# Delete slot
@router.delete("/{slot_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_slot(
    slot_id: int,
    if_match: Optional[str] = Header(None, alias="If-Match"),
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin),
):
    slot = db.get(Slot, slot_id)
    if not slot:
        raise HTTPException(status_code=404, detail="slot not found")
    
    if if_match is None or int(if_match) != slot.version:
        raise HTTPException(status_code=409, detail="slot changed")
    
    # Check if there are active bookings
    from backend.models.booking import Booking
    active_bookings = db.query(Booking).filter(
        Booking.slot_id == slot.id,
        Booking.status == 'booked'
    ).count()
    
    if active_bookings > 0:
        raise HTTPException(
            status_code=400,
            detail="cannot delete slot with active bookings"
        )
    
    db.delete(slot)
    db.commit()
