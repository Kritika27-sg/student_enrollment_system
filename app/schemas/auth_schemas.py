
from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime


class AdminCreate(BaseModel):
    """Schema for creating a new admin."""
    username: str      = Field(..., min_length=3, max_length=50, example="admin")
    email:    EmailStr = Field(..., example="admin@enrollify.com")
    password: str      = Field(..., min_length=6, example="secret123")


class AdminResponse(BaseModel):
    """Schema for admin response — password never included."""
    id:         int
    username:   str
    email:      str
    is_active:  bool
    created_at: Optional[datetime]

    class Config:
        from_attributes = True


class LoginRequest(BaseModel):
    """Schema for login request body."""
    username: str = Field(..., example="admin")
    password: str = Field(..., example="secret123")


class TokenResponse(BaseModel):
    """Schema for token response after successful login."""
    access_token: str
    token_type:   str = "bearer"
    expires_in:   int = 3600


class TokenData(BaseModel):
    """Schema for data stored inside the JWT token."""
    username: Optional[str] = None
