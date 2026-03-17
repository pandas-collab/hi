from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import slots, bookings, auth, users

app = FastAPI(title="Appointment Booking API", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(slots.router)
app.include_router(bookings.router)

@app.get("/")
async def root():
    return {"message": "Appointment Booking API is running"}
