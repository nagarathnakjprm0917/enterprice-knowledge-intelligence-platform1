from fastapi.testclient import TestClient

from ekip.api.main import app


client = TestClient(app)


def test_valid_question():

    response = client.post(
        "/api/v1/query",
        json={
            "question": "How many casual leaves do employees get?",
            "history": [],
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert "question" in data
    assert "answer" in data
    assert "sources" in data

    print()
    print("TEST 1 PASSED")
    print("Response:", data)


def test_conversational_question():

    response = client.post(
        "/api/v1/query",
        json={
            "question": "What about annual leave?",
            "history": [
                {
                    "role": "user",
                    "content": (
                        "How many casual leaves do employees get?"
                    ),
                },
                {
                    "role": "assistant",
                    "content": (
                        "Employees receive 6 Casual Leave "
                        "days annually."
                    ),
                },
            ],
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert "answer" in data
    assert "sources" in data

    print()
    print("TEST 2 PASSED")
    print("Answer:", data["answer"])
    print("Sources:", data["sources"])


def test_empty_question():

    response = client.post(
        "/api/v1/query",
        json={
            "question": "",
            "history": [],
        },
    )

    assert response.status_code == 422

    print()
    print("TEST 3 PASSED")
    print("Empty question rejected with 422")


def test_missing_question():

    response = client.post(
        "/api/v1/query",
        json={
            "history": [],
        },
    )

    assert response.status_code == 422

    print()
    print("TEST 4 PASSED")
    print("Missing question rejected with 422")


def test_invalid_history():

    response = client.post(
        "/api/v1/query",
        json={
            "question": "How many casual leaves do employees get?",
            "history": [
                {
                    "role": "user",
                }
            ],
        },
    )

    assert response.status_code == 422

    print()
    print("TEST 5 PASSED")
    print("Invalid history rejected with 422")


def test_no_answer_question():

    response = client.post(
        "/api/v1/query",
        json={
            "question": (
                "What is the company's policy "
                "for working on Mars?"
            ),
            "history": [],
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert "answer" in data
    assert "sources" in data

    assert len(data["sources"]) == 0

    print()
    print("TEST 6 PASSED")
    print("No-answer response:", data["answer"])
    print("Sources:", data["sources"])