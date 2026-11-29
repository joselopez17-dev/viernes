"""Rutas iniciales de la API."""

from fastapi import APIRouter, Depends, HTTPException, Request
from pymongo import AsyncMongoClient
from pymongo.errors import PyMongoError

from app.core.config import settings

router = APIRouter()


def get_mongo_client(request: Request) -> AsyncMongoClient | None:
    """Obtiene el cliente asociado a la aplicación."""
    return getattr(request.app.state, "mongo_client", None)


@router.get("/health", tags=["Sistema"])
async def health_check() -> dict[str, str]:
    """Comprueba que la API está respondiendo."""
    return {
        "assistant": settings.app_name,
        "status": "online",
        "environment": settings.app_env,
    }


@router.get("/database/ping", tags=["Base de datos"])
async def database_ping(
    mongo_client: AsyncMongoClient | None = Depends(get_mongo_client),
) -> dict[str, str]:
    """Comprueba la conexión con MongoDB Atlas sin revelar credenciales."""
    if mongo_client is None:
        raise HTTPException(
            status_code=503,
            detail="MongoDB no está configurado. Revisa MONGODB_URI en el archivo .env.",
        )

    try:
        await mongo_client.admin.command("ping")
    except PyMongoError as exc:
        raise HTTPException(
            status_code=503,
            detail=(
                "No fue posible conectar con MongoDB. Revisa la URI, "
                "el usuario, la contraseña y la lista de IP permitidas en Atlas."
            ),
        ) from exc

    return {
        "database": "connected",
        "name": settings.mongodb_database,
        "message": "VIERNES se conectó correctamente con MongoDB.",
    }
