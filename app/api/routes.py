"""Rutas iniciales de la API."""

from fastapi import APIRouter

from app.core.config import settings

router = APIRouter()


@router.get("/health", tags=["Sistema"])
async def health_check() -> dict[str, str]:
    """Comprueba que la API está respondiendo."""
    return {
        "assistant": settings.app_name,
        "status": "online",
        "environment": settings.app_env,
    }
