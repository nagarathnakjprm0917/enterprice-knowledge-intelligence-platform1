from fastapi.testclient import TestClient

from ekip.api.main import app


client = TestClient(app)


def print_result(test_name, response):

    print()
    print("=" * 80)
    print(test_name)
    print("=" * 80)

    print("Status Code:", response.status_code)

    data = response.json()

    print("Question:", data.get("question"))
    print("Answer:", data.get("answer"))
    print("Sources:", data.get("sources"))

    return data


def test_casual_leave():

    response = client.post(
        "/api/v1/query",
        json={
            "question": "How many casual leaves do employees get?",
            "history": [],
        },
    )

    data = print_result(
        "TEST 1: Casual Leave",
        response,
    )

    assert response.status_code == 200

    assert "answer" in data

    assert len(data["sources"]) > 0

    assert any(
        source["file_name"] == "leave_policy.pdf"
        for source in data["sources"]
    )


def test_annual_leave():

    response = client.post(
        "/api/v1/query",
        json={
            "question": "How many annual leave days do employees get?",
            "history": [],
        },
    )

    data = print_result(
        "TEST 2: Annual Leave",
        response,
    )

    assert response.status_code == 200

    assert "answer" in data

    assert len(data["sources"]) > 0

    assert any(
        source["file_name"] == "leave_policy.pdf"
        for source in data["sources"]
    )


def test_domestic_flight():

    response = client.post(
        "/api/v1/query",
        json={
            "question": "What class is used for domestic flights?",
            "history": [],
        },
    )

    data = print_result(
        "TEST 3: Domestic Flight",
        response,
    )

    assert response.status_code == 200

    assert "answer" in data

    assert len(data["sources"]) > 0

    assert any(
        source["file_name"] == "travel_policy.pdf"
        for source in data["sources"]
    )


def test_it_security():

    response = client.post(
        "/api/v1/query",
        json={
            "question": (
                "What should employees do "
                "when away from their computer?"
            ),
            "history": [],
        },
    )

    data = print_result(
        "TEST 4: IT Policy",
        response,
    )

    assert response.status_code == 200

    assert "answer" in data

    assert len(data["sources"]) > 0

    assert any(
        source["file_name"] == "it_policy.pdf"
        for source in data["sources"]
    )


def test_conversational_query():

    response = client.post(
        "/api/v1/query",
        json={
            "question": "What about annual leave?",
            "history": [
                {
                    "role": "user",
                    "content": (
                        "How many casual leaves "
                        "do employees get?"
                    ),
                },
                {
                    "role": "assistant",
                    "content": (
                        "Employees receive "
                        "6 Casual Leave days annually."
                    ),
                },
            ],
        },
    )

    data = print_result(
        "TEST 5: Conversational Query",
        response,
    )

    assert response.status_code == 200

    assert "answer" in data

    assert len(data["sources"]) > 0

    assert any(
        source["file_name"] == "leave_policy.pdf"
        for source in data["sources"]
    )


def test_unknown_question():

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

    data = print_result(
        "TEST 6: Unknown Question",
        response,
    )

    assert response.status_code == 200

    assert "answer" in data

    assert "sources" in data

    assert len(data["sources"]) == 0


if __name__ == "__main__":

    print()
    print("=" * 80)
    print("EKIP SPRINT 14 - END-TO-END API TEST")
    print("=" * 80)

    tests = [
        test_casual_leave,
        test_annual_leave,
        test_domestic_flight,
        test_it_security,
        test_conversational_query,
        test_unknown_question,
    ]

    for test in tests:

        try:

            test()

            print()
            print(
                f"PASSED: {test.__name__}"
            )

        except Exception as e:

            print()
            print(
                f"FAILED: {test.__name__}"
            )

            print("Error:", e)

            raise

    print()
    print("=" * 80)
    print("ALL SPRINT 14 TESTS PASSED")
    print("=" * 80)