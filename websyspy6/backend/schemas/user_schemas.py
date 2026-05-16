from pydantic import BaseModel
from datetime import datetime, date
from typing import Optional


class UserBase(BaseModel):
    username: str


class UserCreate(UserBase):
    password: str
    role: str


class UserLogin(BaseModel):
    username: str
    password: str


class UserResponse(UserBase):
    id: int
    role: str
    created_at: datetime

    class Config:
        orm_mode = True


class StudentBase(BaseModel):
    student_id: str
    name: str
    gender: Optional[str] = None
    birth_date: Optional[date] = None
    department: Optional[str] = None
    major: Optional[str] = None
    grade: Optional[str] = None
    class_name: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None


class StudentCreate(StudentBase):
    username: str
    password: str


class StudentUpdate(BaseModel):
    name: Optional[str] = None
    gender: Optional[str] = None
    birth_date: Optional[date] = None
    department: Optional[str] = None
    major: Optional[str] = None
    grade: Optional[str] = None
    class_name: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None


class StudentResponse(StudentBase):
    id: int
    political_status: str
    political_status_date: Optional[date] = None
    created_at: datetime
    user: UserResponse

    class Config:
        orm_mode = True


class AdminBase(BaseModel):
    name: str
    department: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None


class AdminCreate(AdminBase):
    username: str
    password: str


class AdminResponse(AdminBase):
    id: int
    created_at: datetime
    user: UserResponse

    class Config:
        orm_mode = True


class Token(BaseModel):
    access_token: str
    token_type: str
    role: str
    user_id: int


class TokenData(BaseModel):
    username: Optional[str] = None
