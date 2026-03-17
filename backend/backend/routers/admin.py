from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from backend.database import get_db
from backend.models.admin import AdminUser
from backend.security.admin_jwt import authenticate_admin, create_admin_access_token, get_current_admin
from backend.services.slot_admin import create_slot, list_admin_slots, update_slot, delete_slot

router = APIRouter(prefix="/api/admin", tags=["admin"])

@router.post("/login")
def admin_login(credentials: dict, db: Session = Depends(get_db)):
    admin = authenticate_admin(db, credentials["username"], credentials["password"])
    if not admin:
        raise HTTPException(status_code=401, detail="Invalid username or password")
    
    access_token = create_admin_access_token(admin.id)
    return {"access_token": access_token, "token_type": "bearer"}

@router.get("/slots")
def get_admin_slots(
    date: str = Query(None),
    location: str = Query(None),
    current_admin: AdminUser = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    slots = list_admin_slots(db, date_filter=date, location_filter=location)
    return [{"slotId": s.id, "date": str(s.date), "time": str(s.time), "location": s.location, "capacity": s.capacity, "available": s.capacity} for s in slots]

@router.post("/slots")
def create_admin_slot(
    slot_data: dict,
    current_admin: AdminUser = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    return create_slot(
        db,
        current_admin.id,
        date=slot_data["date"],
        time=slot_data["time"],
        location=slot_data["location"],
        capacity=slot_data["capacity"]
    )

@router.patch("/slots/{slot_id}")
def update_admin_slot(
    slot_id: int,
    updates: dict,
    current_admin: AdminUser = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    slot = update_slot(
        db,
        slot_id,
        capacity=updates.get("capacity"),
        active=updates.get("active")
    )
    if not slot:
        raise HTTPException(status_code=404, detail="Slot not found")
    return slot

@router.delete("/slots/{slot_id}", status_code=204)
def delete_admin_slot(
    slot_id: int,
    current_admin: AdminUser = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    if not delete_slot(db, slot_id):
        raise HTTPException(status_code=404, detail="Slot not found")
