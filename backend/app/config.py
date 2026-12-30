"""Application configuration for FindBack QR Lost & Found Recovery System."""

import os
from functools import lru_cache
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Runtime settings loaded from environment variables or defaults."""

    app_name: str = "FindBack – QR-Based Lost & Found Recovery System"
    app_version: str = "1.0.0"
    environment: str = os.getenv("FINDBACK_ENV", "development")

    # MySQL primary URL with SQLite fallback for local dev & CI
    database_url: str = os.getenv(
        "DATABASE_URL",
        "sqlite:///./findback_local.db",
    )

    jwt_secret_key: str = os.getenv(
        "JWT_SECRET_KEY",
        "findback-super-secret-qr-recovery-key-2026",
    )
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 1440

    privacy_salt: str = os.getenv("PRIVACY_SALT", "findback-privacy-salt-99")
    qr_base_url: str = os.getenv("QR_BASE_URL", "https://findback.app/scan")
    cors_origins: str = os.getenv("CORS_ORIGINS", "*")

    class Config:
        env_file = ".env"
        extra = "ignore"


@lru_cache
def get_settings() -> Settings:
    """Return cached application settings instance."""
    return Settings()
