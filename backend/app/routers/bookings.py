from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from app.models.booking import Booking
from app.models.slot import Slot
from app.database import get_db
from app.routers.security import get_current_user

router = APIRouter(prefix="/api/bookings", tags=["bookings"])

@router.post("")
async def create_booking(
    slot_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    slot = db.query(Slot).filter(Slot.id == slot_id, Slot.available == True).first()
    if not slot:
        raise HTTPException(status_code=400, detail="Slot not available")
    
    # Create booking logic
    import uuid
    booking = Booking(
        slot_id=slot_id,
        user_id=current_user.id,
        confirmation_code=str(uuid.uuid4())[:8]
    )
    
    slot.available = False
    db.add(booking)
    db.commit()
    db.refresh(booking)
    
    return booking
