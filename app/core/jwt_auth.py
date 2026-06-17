import uuid
from datetime import datetime, timedelta, timezone
from typing import Any

from jose import jwt, JWTError

from app.core.config import settings
from app.core.security import pwd_context, token_mapped_dict
from app.utils.enums import AuthToken


class JWTAuth:

    @staticmethod
    def convert_to_hash(raw_password: str) -> str:
        return pwd_context.hash(raw_password)

    @staticmethod
    def verify_password(raw_password: str, hashed_password: str) -> bool:
        return pwd_context.verify(raw_password, hashed_password)

    @staticmethod
    def create_token(subject: str, token_type: AuthToken) -> str:
        token_config = token_mapped_dict[token_type]
        expiry_time: int = token_config.get("expiry")
        time_delta = timedelta(
            minutes=expiry_time
        ) if token_type == AuthToken.ACCESS_TOKEN else timedelta(
            days=expiry_time
        )

        expiry = datetime.now(timezone.utc) + time_delta

        # JTI : unique token identifier ( redis key )
        payload = {
            "jti": str(uuid.uuid4()),
            "sub": subject,
            "type": token_config["type"],
            "exp": expiry
        }

        return jwt.encode(
            payload,
            settings.SECRET_KEY,
            algorithm=settings.ALGORITHM
        )

    @staticmethod
    def decode_token(token: str) -> dict[str, Any]:
        try:
            payload = jwt.decode(
                token,
                settings.SECRET_KEY,
                algorithms=[settings.ALGORITHM]
            )
            return payload
        except JWTError:
            raise ValueError("Invalid or expired token")
