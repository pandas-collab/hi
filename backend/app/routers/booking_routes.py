from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from ..database import get_db
from ..models.booking import Booking
from ..auth import get_current_user
from ..models.user import User
from pydantic import BaseModel

router = APIRouter(prefix="/api/bookings", tags=["bookings"])

class BookingResponse(BaseModel):
    id: int
    slot_id: int
    user_id: int
    booked_at: str
    is_cancelled: bool = False
    
    class Config:
        from_attributes = True

@router.get("/", response_model=List[BookingResponse])
async def get_user_bookings(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    bookings = db.query(Booking).filter(Booking.user_id == current_user.id).all()
    return bookings

@router.delete("/{booking_id}")
async def cancel_booking(
    booking_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    booking = db.query(Booking).filter(
        Booking.id == booking_id,
        Booking.user_id == current_user.id,
        Booking.is_cancelled == False
    ).first()
    
    if not booking:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Booking not found or already cancelled"
        )
    
    booking.is_cancelled = True
    db.commit()
    return {"detail": "Booking cancelled successfully"}
