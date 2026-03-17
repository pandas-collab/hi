from fastapi import FastAPI
from backend.routers import auth, users
from fastapi.middleware.cors import CORSMiddleware
from backend.app.routers.auth import router as auth_router

app = FastAPI()
from backend.routers import auth, users

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
