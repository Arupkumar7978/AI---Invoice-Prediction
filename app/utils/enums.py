from enum import Enum


class UserRole(str, Enum):
    ADMIN = "ADMIN"
    ANALYST = "ANALYST"
    POWER_USER = "POWER_USER"
    VIEWER = "VIEWER"


class AuthToken(str, Enum):
    ACCESS_TOKEN = "ACCESS"
    REFRESH_TOKEN = "REFRESH"
