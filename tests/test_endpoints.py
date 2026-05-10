"""Testes dos endpoints raiz, health e métricas."""

import pytest
from fastapi import status
from fastapi.testclient import TestClient

from main import app


@pytest.fixture
def client() -> TestClient:
    """Cliente HTTP síncrono contra a aplicação."""
    return TestClient(app)


class TestRootHealthMetrics:
    """Endpoints globais sem domínio de negócio específico."""

    def test_root_endpoint(self, client: TestClient) -> None:
        """Testa endpoint raiz."""
        response = client.get("/")

        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data["status"] == "running"
        assert data["docs"] == "/docs"
        assert data["health"] == "/health"
        assert data["metrics"] == "/metrics"
        assert data["rd_conversas"] == "/v1/rd-conversas"

    def test_health_check(self, client: TestClient) -> None:
        """Testa endpoint de health check."""
        response = client.get("/health")

        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data["status"] == "healthy"
        assert "version" in data
        assert "timestamp" in data

    def test_metrics_endpoint(self, client: TestClient) -> None:
        """Testa endpoint de métricas."""
        response = client.get("/metrics")

        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert isinstance(data, dict)
