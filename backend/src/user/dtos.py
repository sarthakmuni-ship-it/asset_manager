from pydantic import BaseModel, EmailStr
from src.user.models import RoleEnum

class UserSchema(BaseModel):
    name: str
    username: str
    password: str
    email: EmailStr
    role: RoleEnum

class UserResponseSchema(BaseModel):
    id: int
    name: str
    username: str
    email: str
    role: RoleEnum

    class Config:
        from_attributes = True

class LoginSchema(BaseModel):
    username: str
    password: str