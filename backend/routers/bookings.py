from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from pydantic import BaseModel
from datetime import datetime

from ..models.slot import Slot, User
from ..database import get_db
from ..security import get_current_user

router = APIRouter(prefix="/api/bookings", tags=["bookings"])

class BookingResponse(BaseModel):
    id: int
    slot_id: int
    user_id: int
    booked_at: datetime
    slot: dict
    status: str
    
    class Config:
        orm_mode = True

class CancelBookingRequest(BaseModel):
    slot_id: int

@router.get("/", response_model=List[BookingResponse])
async def get_my_bookings(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get all bookings for authenticated user"""
    bookings = db.query(Slot).filter(
        Slot.is_booked == True,
        Slot.booked_user_id == current_user.id
    ).order_by(Slot.start_time.desc()).all()
    
    response = []
    for booking in bookings:
        response.append(BookingResponse(
            id=booking.id,
            slot_id=booking.id,
            user_id=current_user.id,
            booked_at=booking.updated_at,
            slot={
                "id": booking.id,
                "title": booking.title,
                "start_time": booking.start_time,
                "end_time": booking.end_time,
                "location": booking.location
            },
            status="booked"
        ))
    
    return response

@router.delete("/{slot_id}", status_code=status.HTTP_204_NO_CONTENT)
async def cancel_booking(
    slot_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Cancel a booking for authenticated user"""
    slot = db.query(Slot).filter(
        Slot.id == slot_id,
        Slot.is_booked == True,
        Slot.booked_user_id == current_user.id
    ).first()
    
    if not slot:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Booking not found"
        )
    
    # Free up the slot
    slot.is_booked = False
    slot.booked_user_id = None
    slot.updated_at = datetime.utcnow()
    
    db.commit()
    
    return {"detail": "Booking cancelled successfully"}
