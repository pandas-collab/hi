from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.backend.app.routers import users, auth, slots, admin, booking

app = FastAPI(title="Appointment Booking API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(users.router, prefix="/api", tags=["users"])
app.include_router(auth.router, prefix="/api", tags=["auth"])
app.include_router(slots.router, prefix="/api", tags=["slots"])
app.include_router(admin.router, prefix="/api", tags=["admin"])
app.include_router(booking.router, prefix="/api", tags=["booking"])
