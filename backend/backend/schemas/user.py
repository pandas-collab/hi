from pydantic import BaseModel, EmailStr
from typing import Optional

class UserCreate(BaseModel):
    email: EmailStr
    name: str
    password: str
    mobile: str

class UserResponse(BaseModel):
    id: int
    email: EmailStr
    name: str
    mobile: str

    class Config:
        from_attributes = True
