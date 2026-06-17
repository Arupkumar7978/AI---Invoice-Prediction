from datetime import datetime, timezone

from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.jwt_auth import JWTAuth
from app.models.user import User
from app.repositories.user_repository import UserRepository
from app.schemas.user_schema import UserCreate
from app.services.token_service import TokenService
from app.utils.enums import AuthToken


class AuthService:
    def __init__(self, db: AsyncSession):
        self.user_repository = UserRepository(db)

    async def register_user(self, user_data: UserCreate) -> User:
        is_existing_email = await self.user_repository.get_by_email(user_data.email)

        if is_existing_email:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email already registered")

        is_existing_username = await self.user_repository.get_by_username(user_data.username)

        if is_existing_username:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Username already registered")

        password = JWTAuth.convert_to_hash(user_data.password)

        user = User(
            username=user_data.username,
            email=user_data.email,
            role=user_data.role,
            name=user_data.name,
            hashed_password=password
        )
        return await self.user_repository.create(user)

    async def login_user(self, email: str, password: str) -> dict[str, str]:

        user = await self.user_repository.get_by_email(email)

        # If user not found
        if not user:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

        is_valid_password = JWTAuth.verify_password(password, user.hashed_password)

        if not is_valid_password:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

        access_token = JWTAuth.create_token(str(user.id), token_type=AuthToken.ACCESS_TOKEN)
        refresh_token = JWTAuth.create_token(str(user.id), token_type=AuthToken.REFRESH_TOKEN)

        return {"access_token": access_token, "refresh_token": refresh_token}

    @staticmethod
    async def refresh_token(refresh_token: str) -> dict[str, str]:
        try:
            payload = JWTAuth.decode_token(refresh_token)
            token_type = payload.get("type")
            token_uuid = str(payload.get("jti"))

            if token_type is None or token_type != AuthToken.REFRESH_TOKEN:
                raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid refresh token")

            if await TokenService.is_blacklisted(token_uuid):
                raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Refresh token revoked")

            # generate new access and refresh token
            user_uuid = payload.get("sub")
            access_token = JWTAuth.create_token(str(user_uuid), token_type=AuthToken.ACCESS_TOKEN)
            new_refresh_token = JWTAuth.create_token(str(user_uuid), token_type=AuthToken.REFRESH_TOKEN)

            # blacklist old generated token
            token_exp_time = int(str(payload.get("exp")))
            current_timestamp = int(datetime.now(timezone.utc).timestamp())
            ttl = token_exp_time - current_timestamp
            await TokenService.blacklist_token(token_uuid, ttl)

            return {"access_token": access_token, "refresh_token": new_refresh_token}

        except Exception:
            raise HTTPException(
                status_code=401,
                detail="Invalid refresh token"
            )
