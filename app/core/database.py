"""Gestión del cliente asíncrono de MongoDB."""

from pymongo import AsyncMongoClient

from app.core.config import settings


def create_mongo_client() -> AsyncMongoClient | None:
    """Crea el cliente de MongoDB si existe una URI configurada.

    La conexión de red se comprueba mediante un comando ping en el endpoint
    o en el script de diagnóstico, no durante la creación del cliente.
    """
    uri = settings.mongodb_uri.strip()
    if not uri:
        return None

    return AsyncMongoClient(
        uri,
        serverSelectionTimeoutMS=5_000,
    )
