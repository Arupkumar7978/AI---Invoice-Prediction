from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, EmailStr, Field

from app.utils.enums import UserRole


# DTO
class UserCreate(BaseModel):
    email: EmailStr
    username: str = Field(min_length=4, max_length=20)
    password: str = Field(min_length=8, max_length=128)
    name: str = Field(min_length=2, max_length=50)
    role: UserRole = Field(default=UserRole.ANALYST)


class UserResponse(BaseModel):
    id: UUID
    email: EmailStr
    username: str
    is_active: bool
    created_at: datetime

    model_config = {
        "from_attributes": True
    }
