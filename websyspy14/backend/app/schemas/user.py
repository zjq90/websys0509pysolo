from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class LoginRequest(BaseModel):
    username: str
    password: str


class LoginResponse(BaseModel):
    id: int
    username: str
    name: str
    role: str
    department: Optional[str] = ""
    phone: Optional[str] = ""
    email: Optional[str] = ""


class UserCreate(BaseModel):
    username: str
    password: str
    name: str
    role: str = "postdoc"
    department: Optional[str] = ""
    phone: Optional[str] = ""
    email: Optional[str] = ""


class UserUpdate(BaseModel):
    name: Optional[str] = None
    department: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None


class UserOut(BaseModel):
    id: int
    username: str
    name: str
    role: str
    department: Optional[str] = ""
    phone: Optional[str] = ""
    email: Optional[str] = ""
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True
