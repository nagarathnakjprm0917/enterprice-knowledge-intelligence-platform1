from fastapi.testclient import TestClient

from ekip.api.main import app


client = TestClient(app)


def test_health_check():

    response = client.get(
        "/health"
    )

    assert response.status_code == 200

    assert response.json()["status"] == "healthy"


def test_query_validation():

    response = client.post(
        "/api/v1/query",
        json={
            "question": ""
        },
    )

    assert response.status_code == 422