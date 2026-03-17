from pydantic import BaseModel, Field

class AdminLoginRequest(BaseModel):
    username: str = Field(..., example="admin")
    password: str = Field(..., example="secret")

class AdminLoginResponse(BaseModel):
    accessToken: str
    tokenType: str = "bearer"
