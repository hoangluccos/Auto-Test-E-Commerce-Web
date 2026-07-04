"""Centralized configuration.

All runtime configuration comes from environment variables (prefix ``TEST_``)
or a local ``.env`` file — never hardcode URLs or credentials in tests.
"""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_prefix="TEST_",
        extra="ignore",
    )

    base_url: str = "https://automationexercise.com"
    default_timeout_ms: int = 10_000
    navigation_timeout_ms: int = 30_000


@lru_cache
def get_settings() -> Settings:
    """Return the settings singleton (cached for the whole test session)."""
    return Settings()
