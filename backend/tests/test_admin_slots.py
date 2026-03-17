import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from backend.db.session import Base
from backend.models.slot import Slot
from backend.services.admin_slot_service import AdminSlotService
from backend.schemas.slot import SlotCreateRequest, SlotUpdateRequest

DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(DATABASE_URL)
TestingSessionLocal = sessionmaker(bind=engine)

@pytest.fixture
def db():
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=engine)

def test_create_slot(db):
    request = SlotCreateRequest(date="2024-05-01", time="10:00", location="Room A", capacity=10)
    slot = AdminSlotService.create_slot(db, request)
    assert slot.date == "2024-05-01"
    assert slot.time == "10:00"
    assert slot.max_capacity == 10
    assert slot.available == 10

def test_get_slots(db):
    service = AdminSlotService
    slot1 = service.create_slot(db, SlotCreateRequest(date="2024-05-01", time="10:00", location="Room A", capacity=10))
    slot2 = service.create_slot(db, SlotCreateRequest(date="2024-05-02", time="11:00", location="Room B", capacity=15))
    
    slots = service.get_slots(db)
    assert len(slots) == 2
    
    filtered = service.get_slots(db, date="2024-05-01")
    assert len(filtered) == 1

def test_update_slot(db):
    service = AdminSlotService
    slot = service.create_slot(db, SlotCreateRequest(date="2024-05-01", time="10:00", location="Room A", capacity=10))
    
    updated = service.update_slot(db, slot.id, SlotUpdateRequest(location="Room B", capacity=15))
    assert updated.location == "Room B"
    assert updated.max_capacity == 15
    assert updated.available >= 15

def test_delete_slot(db):
    service = AdminSlotService
    slot = service.create_slot(db, SlotCreateRequest(date="2024-05-01", time="10:00", location="Room A", capacity=10))
    
    deleted = service.delete_slot(db, slot.id)
    assert deleted.status == "cancelled"
    assert deleted.available == 0
    
    missing = service.delete_slot(db, 999)
    assert missing is None
