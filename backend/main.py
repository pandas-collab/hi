from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.app.routers.auth import router as auth_router

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)

# Admin router
from backend.routers.admin import router as admin_router
app.include_router(admin_router, prefix="/api/admin", tags=["admin"])
