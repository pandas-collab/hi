from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from models.appointments import Base
from database import engine
from routers import slots, auth, users

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Bookings API")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(slots.router, prefix="/api")
app.include_router(auth.router, prefix="/api")
app.include_router(users.router, prefix="/api")

@app.get("/")
async def root():
    return {"message": "Bookings API running"}
