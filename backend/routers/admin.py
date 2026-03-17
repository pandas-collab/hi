from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from backend.db.session import get_db
from backend.security.auth import verify_admin_password, create_admin_token
from backend.services.admin_slot_service import AdminSlotService
from backend.schemas.admin import AdminLoginRequest, AdminLoginResponse
from backend.schemas.slot import SlotCreateRequest, SlotResponse, SlotUpdateRequest

router = APIRouter(prefix="/api/admin")

@router.post("/login", response_model=AdminLoginResponse)
async def admin_login(login_data: AdminLoginRequest):
    if not verify_admin_password(login_data.username, login_data.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = create_admin_token(login_data.username)
    return AdminLoginResponse(accessToken=token, tokenType="bearer")

@router.post("/slots", response_model=SlotResponse, status_code=201)
async def create_slot(
    slot_data: SlotCreateRequest,
    db: Session = Depends(get_db)
):
    slot = AdminSlotService.create_slot(db, slot_data)
    return SlotResponse(
        slotId=slot.id,
        date=slot.date,
        time=slot.time,
        location=slot.location,
        capacity=slot.max_capacity,
        available=slot.available
    )

@router.get("/slots", response_model=List[SlotResponse])
async def list_slots(
    date: Optional[str] = Query(None, description="Filter by date"),
    location: Optional[str] = Query(None, description="Filter by location"),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db)
):
    slots = AdminSlotService.get_slots(db, date, location, skip, limit)
    return [
        SlotResponse(
            slotId=s.id,
            date=s.date,
            time=s.time,
            location=s.location,
            capacity=s.max_capacity,
            available=s.available,
            status=s.status
        )
        for s in slots
    ]

@router.patch("/slots/{slot_id}", response_model=SlotResponse)
async def update_slot(
    slot_id: int,
    slot_data: SlotUpdateRequest,
    db: Session = Depends(get_db)
):
    slot = AdminSlotService.update_slot(db, slot_id, slot_data)
    if not slot:
        raise HTTPException(status_code=404, detail="Slot not found")
    return SlotResponse(
        slotId=slot.id,
        date=slot.date,
        time=slot.time,
        location=slot.location,
        capacity=slot.max_capacity,
        available=slot.available
    )

@router.delete("/slots/{slot_id}", status_code=204)
async def delete_slot(
    slot_id: int,
    db: Session = Depends(get_db)
):
    slot = AdminSlotService.delete_slot(db, slot_id)
    if not slot:
        raise HTTPException(status_code=404, detail="Slot not found")
    return None
