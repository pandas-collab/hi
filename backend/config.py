from pydantic import BaseSettings

class Settings(BaseSettings):
    database_url: str = "postgresql://user:password@localhost/app"
    secret_key: str = "your-secret-key"
    mailhog_host: str = "localhost"
    mailhog_port: int = 1025
    
    class Config:
        env_file = ".env"

settings = Settings()
