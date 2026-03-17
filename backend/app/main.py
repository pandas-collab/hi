from fastapi import FastAPI
from backend.routers import auth, users, bookings

app = FastAPI()
for r in [auth.router, users.router, bookings.router]:
    app.include_router(r)
