from functools import lru_cache

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str
    APP_DESCRIPTION: str
    APP_VERSION: str

    DB_HOST: str
    DB_PORT: int
    DB_NAME: str
    DB_USER: str
    DB_PASSWORD: str
    PGSSLMODE: str
    PGCHANNELBINDING: str

    SECRET_KEY: str
    ALGORITHM: str

    ACCESS_TOKEN_EXPIRE_MINUTES: int
    REFRESH_TOKEN_EXPIRE_DAYS: int

    REDIS_HOST: str
    REDIS_PORT: int

    CLOUD_STORAGE_ACCOUNT_ID: str
    CLOUD_STORAGE_ACCESS_KEY_ID: str
    CLOUD_STORAGE_SECRET_ACCESS_KEY: str
    CLOUD_STORAGE_BUCKET_NAME: str
    CLOUD_STORAGE_ENDPOINT_URL: str
    CLOUD_STORAGE_REGION: str

    class Config:
        env_file = ".env"


@lru_cache
def get_settings():
    return Settings()


settings = get_settings()
