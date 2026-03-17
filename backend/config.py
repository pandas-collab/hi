from pydantic import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    secret_key: str = "your-secret-key-change-in-production"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    database_url: str = "postgresql://user:password@localhost/booking_system"
    mailhog_host: str = "localhost"
    mailhog_port: int = 1025
    
    class Config:
        env_file = ".env"

def get_settings() -> Settings:
    return Settings()
