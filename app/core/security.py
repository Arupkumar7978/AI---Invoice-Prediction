from typing import TypedDict

from passlib.context import CryptContext

from app.core.config import settings
from app.utils.enums import AuthToken


class TokenConfig(TypedDict):
    expiry: int
    type: str

token_mapped_dict: dict[AuthToken, TokenConfig] = {
        AuthToken.ACCESS_TOKEN: {
            "expiry": settings.ACCESS_TOKEN_EXPIRE_MINUTES,
            "type": AuthToken.ACCESS_TOKEN.value,
        },
        AuthToken.REFRESH_TOKEN: {
            "expiry": settings.REFRESH_TOKEN_EXPIRE_DAYS,
            "type": AuthToken.REFRESH_TOKEN.value,
        }
    }

pwd_context = CryptContext(schemes=["bcrypt"], deprecated = "auto")
