from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime

class UserCreate(BaseModel):
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: str
    email: EmailStr
    created_at: datetime

    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class DocumentCreate(BaseModel):
    title: str
    category: str
    sub_category: Optional[str] = None
    board_university: Optional[str] = None
    roll_no: Optional[str] = None
    registration_code: Optional[str] = None
    passing_year: Optional[str] = None
    score: Optional[str] = None
    status: str = "pending"
    file_data: Optional[str] = None

class DocumentResponse(DocumentCreate):
    id: str
    user_id: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True