from datetime import datetime
from typing import List, Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from backend.database import get_db
from backend.models.slot import Slot
from backend.slot_schema import SlotSchema

router = APIRouter(prefix="/api/slots", tags=["slots"])

@router.get("/", response_model=List[SlotSchema])
async def list_available_slots(
    date_from: Optional[datetime] = Query(None),
    date_to: Optional[datetime] = Query(None),
    db: Session = Depends(get_db)
):
    """List available parking slots with optional date filter."""
    query = db.query(Slot)
    if date_from:
        query = query.filter(Slot.start_time >= date_from)
    if date_to:
        query = query.filter(Slot.end_time <= date_to)
    return query.filter(Slot.status == "available").all()
