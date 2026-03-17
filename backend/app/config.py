from pydantic import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    database_url: str = "postgresql://postgres:password@localhost:5432/bookingapp"
    secret_key: str = "dev-secret-key-change-in-production"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    mailhog_host: str = "localhost"
    mailhog_port: int = 1025
    frontend_url: str = "http://localhost:5173"
    
    class Config:
        env_file = ".env"

settings = Settings()
