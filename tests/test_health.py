"""Pruebas básicas de disponibilidad de la API."""

from fastapi.testclient import TestClient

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
