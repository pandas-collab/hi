from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from backend.models import Booking, User
from backend.database import get_db
from ..security import get_current_user

router = APIRouter(prefix="/users", tags=["users"])

@router.get("/me")
def get_me(current: User = Depends(get_current_user)):
    return {"id": current.id, "name": current.name, "email": current.email, "mobile": current.mobile}

@router.get("/me/bookings")
def list_my_bookings(db: Session = Depends(get_db),
                     current: User = Depends(get_current_user)):
    return db.query(Booking).filter(Booking.user_id == current.id).all()
