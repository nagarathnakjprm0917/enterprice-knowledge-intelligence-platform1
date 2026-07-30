from fastapi.testclient import TestClient

from ekip.api.main import app


client = TestClient(app)


def test_query_endpoint():

    response = client.post(
        "/api/v1/query",
        json={
            "question": (
                "How many casual leaves "
                "are employees entitled to?"
            )
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert "question" in data

    assert "answer" in data

    assert data["question"] == (
        "How many casual leaves "
        "are employees entitled to?"
    )