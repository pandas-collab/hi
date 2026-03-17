from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..services.booking_service import BookingService
from ..services.email_service import EmailService
from ..security import get_current_user
from ..schemas.booking_schemas import (
    BookingCreateRequest,
    BookingCreateResponse,
    BookingListResponse,
    BookingConfirmationResponse
)

router = APIRouter(prefix="/api", tags=["bookings"])

@router.post("/bookings", response_model=BookingCreateResponse, status_code=201)
async def create_booking(
    booking: BookingCreateRequest,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    try:
        booking_service = BookingService(db)
        created_booking = booking_service.create_booking(
            user_id=current_user.id,
            slot_id=booking.slotId
        )
        
        # Send confirmation email
        email_service = EmailService()
        email_service.send_booking_confirmation(
            current_user.email,
            {
                "bookingId": created_booking.booking_id,
                "name": current_user.name,
                "date": str(created_booking.slot.date),
                "time": str(created_booking.slot.time),
                "location": created_booking.slot.location
            }
        )
        
        return BookingCreateResponse(
            bookingId=created_booking.booking_id,
            slotId=created_booking.slot_id,
            date=str(created_booking.slot.date),
            time=str(created_booking.slot.time),
            location=created_booking.slot.location
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/bookings", response_model=list[BookingListResponse])
async def get_user_bookings(
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    booking_service = BookingService(db)
    bookings = booking_service.get_user_bookings(current_user.id)
    
    return [
        {
            "bookingId": b.booking_id,
            "slotId": b.slot_id,
            "date": str(b.slot.date),
            "time": str(b.slot.time),
            "location": b.slot.location,
            "status": b.status.value
        }
        for b in bookings
    ]

@router.get("/confirmation/{booking_id}", response_model=BookingConfirmationResponse)
async def get_booking_confirmation(
    booking_id: int,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    booking_service = BookingService(db)
    booking = booking_service.get_booking_by_id(booking_id, current_user.id)
    
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")
    
    return BookingConfirmationResponse(
        bookingId=booking.booking_id,
        slotId=booking.slot_id,
        date=str(booking.slot.date),
        time=str(booking.slot.time),
        location=booking.slot.location,
        status=booking.status.value
    )

@router.delete("/bookings/{booking_id}", status_code=204)
async def cancel_booking(
    booking_id: int,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    booking_service = BookingService(db)
    try:
        booking_service.cancel_booking(booking_id, current_user.id)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
