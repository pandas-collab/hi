
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from backend.backend.backend.backend.database import get_db
from backend.backend.backend.backend.services.appointment_service import AppointmentService
from backend.backend.backend.backend.models.user import User
from backend.backend.backend.backend.security import get_current_user

router = APIRouter()

@router.get("/api/bookings")
def get_user_bookings(current_user: User = Depends(get_current_user)):
    bookings = AppointmentService.list_user_bookings(current_user.id)
    return [
        {
            "bookingId": b.id,
            "slotId": b.slot_id,
            "date": b.date,
            "time": b.time,
            "location": b.location,
            "status": b.status.value
        } for b in bookings
    ]

@router.delete("/api/bookings/{booking_id}", status_code=204)
def cancel_user_booking(
    booking_id: int,
    current_user: User = Depends(get_current_user)
):
    booking = AppointmentService.cancel_booking(booking_id, current_user.id)
    if not booking:
        raise HTTPException(
            status_code=404, detail="Booking not found or not owned by user"
        )
    return None
