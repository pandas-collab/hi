from fastapi import FastAPI
from backend.app.routers import admin
import os
from dotenv import load_dotenv

load_dotenv()
app = FastAPI()

app.include_router(admin.router)

@app.get("/")
def root():
    return {"message": "coworking api v1"}
