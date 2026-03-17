from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models.booking import Booking
from schemas.booking import BookingCreate, BookingResponse
from security import get_current_user

router = APIRouter(prefix="/api/bookings", tags=["bookings"])

@router.post("/", response_model=BookingResponse)
def create_booking(
    booking: BookingCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    db_booking = Booking(**booking.dict())
    db.add(db_booking)
    db.commit()
    db.refresh(db_booking)
    return db_booking

@router.get("/my-bookings", response_model=list[BookingResponse])
def get_user_bookings(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user),
    skip: int = 0,
    limit: int = 100
):
    bookings = db.query(Booking).filter(
        Booking.user_id == current_user.id
    ).offset(skip).limit(limit).all()
    return bookings
