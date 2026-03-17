from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import Optional, List
from app.database import get_db
from app.services.slot_service import SlotService
from app.models.slot import Slot
from app.models.booking import Booking
from app.security import get_current_user
from app.models.user import User

router = APIRouter(prefix="/api", tags=["slots"])

class SlotResponse:
    slotId: int
    date: str
    time: str
    location: str
    capacity: int
    available: int
    
    class Config:
        orm_mode = True

class BookingResponse:
    bookingId: int
    slotId: int
    date: str
    time: str
    location: str
    
    class Config:
        orm_mode = True

@router.get("/slots", response_model=list[dict])
def get_slots(
    date: Optional[str] = None,
    location: Optional[str] = None,
    db: Session = Depends(get_db)
):
    slots = SlotService.get_available_slots(db, date, location)
    result = []
    
    for slot in slots:
        booked = db.query(Booking).filter(
            Booking.slot_id == slot.id,
            Booking.status == "booked"
        ).count()
        available = max(0, slot.capacity - booked)
        
        result.append({
            "slotId": slot.id,
            "date": str(slot.date),
            "time": str(slot.time),
            "location": slot.location,
            "capacity": slot.capacity,
            "available": available
        })
    
    return result

@router.post("/bookings", response_model=dict)
def create_booking(
    booking_data: dict,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    try:
        booking = SlotService.book_slot(
            db, current_user.id, booking_data["slotId"]
        )
        slot = db.query(Slot).filter(Slot.id == booking.slot_id).first()
        
        return {
            "bookingId": booking.id,
            "slotId": slot.id,
            "date": str(slot.date),
            "time": str(slot.time),
            "location": slot.location
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/bookings", response_model=list[dict])
def get_user_bookings(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    bookings = SlotService.get_user_bookings(db, current_user.id)
    result = []
    
    for booking in bookings:
        slot = db.query(Slot).filter(Slot.id == booking.slot_id).first()
        if slot:
            result.append({
                "bookingId": booking.id,
                "slotId": slot.id,
                "date": str(slot.date),
                "time": str(slot.time),
                "location": slot.location,
                "status": booking.status
            })
    
    return result
