from pydantic import BaseSettings

class Settings(BaseSettings):
    db_host: str = "localhost"
    db_port: int = 5432
    db_user: str = "postgres"
    db_password: str = "postgres"
    db_name: str = "appointments"
    
    secret_key: str = "your-secret-key"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    
    mailhog_host: str = "localhost"
    mailhog_port: int = 1025
    
    class Config:
        env_file = ".env"

settings = Settings()
