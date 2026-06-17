from uuid import UUID

from fastapi import Depends
from fastapi import HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.ext.asyncio import AsyncSession
from starlette import status

from app.core.database import get_db
from app.core.jwt_auth import JWTAuth
from app.repositories.user_repository import UserRepository
from app.services.token_service import TokenService
from app.utils.enums import AuthToken

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="api/v1/auth/login")

credentials_exception = HTTPException(
    status_code=status.HTTP_401_UNAUTHORIZED,
    detail="Could not validate credentials",
    headers={"WWW-Authenticate": "Bearer"}
)

inactive_exception = HTTPException(
    status_code=status.HTTP_403_FORBIDDEN,
    detail="Inactive user",
)


async def get_current_user(
        token: str = Depends(oauth2_scheme),
        db: AsyncSession = Depends(get_db)
):
    try:
        payload = JWTAuth.decode_token(token)
        token_type = payload.get("type")
        token_uuid = str(payload.get("jti"))

        if token_uuid is None or token_type is None or token_type != AuthToken.ACCESS_TOKEN:
            raise credentials_exception

        if await TokenService.is_blacklisted(token_uuid):
            raise credentials_exception

        user_id = payload.get("sub")

        if not user_id:
            raise credentials_exception

        user_uuid = UUID(user_id)
    except Exception as e:
        print("Exception :: -> ", e)
        raise credentials_exception

    user = await UserRepository(db).get_user_by_uuid(user_uuid)

    if not user:
        raise credentials_exception

    if not user.is_active:
        raise inactive_exception

    return user
