
from pydantic import BaseModel, Field, EmailStr
from typing import Literal
from datetime import datetime


# ==========================================
# USER REGISTRATION SCHEMA
# ==========================================

class UserCreate(BaseModel):

    full_name: str = Field(
        min_length=2,
        max_length=100
    )

    email: EmailStr

    password: str = Field(
        min_length=8,
        max_length=128
    )

    role: Literal[
        "student",
        "teacher",
        "assistant",
        "admin"
    ]


# ==========================================
# USER RESPONSE SCHEMA
# ==========================================

class UserResponse(BaseModel):

    id: int

    full_name: str

    email: str

    role: str

    account_status: str

    created_at: datetime

    class Config:
        from_attributes = True
