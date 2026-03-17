
from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session
from backend.schemas.slot_schema import SlotCreate, SlotOut, SlotsOut, SlotUpdate
from backend.services.slot_service import create_slot, get_slots, get_slot, update_slot, delete_slot

@router.post("/admin/slots", response_model=SlotOut, status_code=status.HTTP_201_CREATED)
def admin_create_slot(
    slot: SlotCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_admin)
):
    return SlotOut.from_orm(create_slot(db, slot))

@router.get("/admin/slots", response_model=SlotsOut, status_code=status.HTTP_200_OK)
def admin_list_slots(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_admin)
):
    return SlotsOut(slots=[SlotOut.from_orm(slot) for slot in get_slots(db)])

@router.get("/admin/slots/{slot_id}", response_model=SlotOut, status_code=status.HTTP_200_OK)
def admin_get_slot(
    slot_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_admin)
):
    slot = get_slot(db, slot_id)
    if not slot:
        raise HTTPException(status_code=404, detail="Slot not found")
    return SlotOut.from_orm(slot)

@router.patch("/admin/slots/{slot_id}", response_model=SlotOut, status_code=status.HTTP_200_OK)
def admin_update_slot(
    slot_id: int,
    slot_update: SlotUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_admin)
):
    slot = update_slot(db, slot_id, slot_update)
    if not slot:
        raise HTTPException(status_code=404, detail="Slot not found")
    return SlotOut.from_orm(slot)

@router.delete("/admin/slots/{slot_id}", status_code=status.HTTP_204_NO_CONTENT)
def admin_delete_slot(
    slot_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_admin)
):
    if not delete_slot(db, slot_id):
        raise HTTPException(status_code=404, detail="Slot not found")
