from app.core.redis_client import redis_client


class TokenService:

    @staticmethod
    async def blacklist_token(token_uuid: str, expires_in: int):
        await redis_client.set(f"blacklist:{token_uuid}", "true", ex=expires_in)

    @staticmethod
    async def is_blacklisted(token_uuid: str) -> bool:
        return await redis_client.exists(f"blacklist:{token_uuid}") is not None
