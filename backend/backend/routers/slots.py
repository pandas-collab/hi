from fastapi import APIRouter, Query, Depends
from sqlalchemy.orm import Session
from typing import Optional
from datetime import date
from ..database import get_db
from ..services.slot_service import SlotService
from ..schemas.slot_schemas import AvailableSlotResponse

router = APIRouter(prefix="/api", tags=["slots"])

@router.get("/slots", response_model=list[AvailableSlotResponse])
async def get_available_slots(
    date: Optional[date] = Query(None, description="YYYY-MM-DD"),
    location: Optional[str] = Query(None),
    db: Session = Depends(get_db)
):
    slot_service = SlotService(db)
    return slot_service.get_available_slots(date, location)
