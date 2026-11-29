"""Pruebas de disponibilidad de la API y del endpoint de MongoDB."""

from fastapi.testclient import TestClient

from app.api.routes import get_mongo_client
from app.main import app

client = TestClient(app)


def test_root_returns_welcome_message() -> None:
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["message"] == "VIERNES está en línea."


def test_health_check_reports_online() -> None:
    response = client.get("/api/v1/health")

    assert response.status_code == 200
    assert response.json()["assistant"] == "VIERNES"
    assert response.json()["status"] == "online"


def test_database_ping_requires_mongo_configuration() -> None:
    app.dependency_overrides[get_mongo_client] = lambda: None
    try:
        response = client.get("/api/v1/database/ping")
    finally:
        app.dependency_overrides.pop(get_mongo_client, None)

    assert response.status_code == 503
    assert "MONGODB_URI" in response.json()["detail"]


def test_database_ping_with_mock_client() -> None:
    class FakeAdmin:
        async def command(self, command_name: str) -> dict[str, int]:
            assert command_name == "ping"
            return {"ok": 1}

    class FakeMongoClient:
        admin = FakeAdmin()

    app.dependency_overrides[get_mongo_client] = lambda: FakeMongoClient()
    try:
        response = client.get("/api/v1/database/ping")
    finally:
        app.dependency_overrides.pop(get_mongo_client, None)

    assert response.status_code == 200
    assert response.json()["database"] == "connected"
