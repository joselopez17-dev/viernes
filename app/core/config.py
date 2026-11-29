"""Configuración central cargada desde variables de entorno."""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Ajustes de ejecución de la aplicación."""

    app_name: str = "VIERNES"
    app_env: str = "development"
    api_v1_prefix: str = "/api/v1"
    mongodb_uri: str = ""
    mongodb_database: str = "viernes"
    openai_api_key: str = ""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    """Devuelve una instancia reutilizable de la configuración."""
    return Settings()


settings = get_settings()
