from fastapi import APIRouter
from fastapi import Depends

from app.dependencies.auth import get_current_user
from app.models.user import User
from app.schemas.user_schema import UserResponse

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/profile-info", response_model=UserResponse)
async def get_current_logged_user(current_user: User = Depends(get_current_user)):
    return current_user
