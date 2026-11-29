"""Prueba local de conexión, escritura y lectura en MongoDB Atlas.

Ejecutar desde la raíz del proyecto:
    python -m scripts.test_database

El documento de prueba se elimina al terminar.
"""

import asyncio
from datetime import datetime, timezone
from uuid import uuid4

from pymongo import AsyncMongoClient
from pymongo.errors import PyMongoError

from app.core.config import settings


async def run_database_test() -> None:
    """Hace ping, inserta un documento, lo recupera y lo elimina."""
    uri = settings.mongodb_uri.strip()
    if not uri:
        raise RuntimeError(
            "MONGODB_URI no está configurada. Revisa el archivo .env."
        )

    client = AsyncMongoClient(uri, serverSelectionTimeoutMS=5_000)
    test_id = f"viernes-connection-test-{uuid4().hex}"
    collection = client[settings.mongodb_database]["_connection_tests"]
    inserted = False

    try:
        await client.admin.command("ping")
        print("OK: conexión con MongoDB Atlas establecida.")

        document = {
            "_id": test_id,
            "message": "VIERNES puede guardar y recuperar información.",
            "created_at": datetime.now(timezone.utc),
        }
        await collection.insert_one(document)
        inserted = True
        print("OK: documento de prueba guardado.")

        recovered = await collection.find_one({"_id": test_id})
        if recovered is None or recovered.get("message") != document["message"]:
            raise RuntimeError("El documento no se pudo recuperar correctamente.")

        print("OK: documento de prueba recuperado correctamente.")
        print(f"Base de datos utilizada: {settings.mongodb_database}")

    except PyMongoError as exc:
        print(
            "ERROR de MongoDB. Revisa MONGODB_URI, las credenciales "
            "del usuario de base de datos y la lista de IP permitidas en Atlas."
        )
        print(f"Tipo de error: {type(exc).__name__}")
        raise
    finally:
        if inserted:
            await collection.delete_one({"_id": test_id})
        await client.close()


def main() -> None:
    """Punto de entrada del script."""
    asyncio.run(run_database_test())


if __name__ == "__main__":
    main()
