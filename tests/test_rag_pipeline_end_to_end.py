import sys
from pathlib import Path

# Add project root to Python path
PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


from ekip.pipelines.rag_pipeline import RAGPipeline


def main():

    print()
    print("=" * 80)
    print("END-TO-END RAG PIPELINE TEST")
    print("=" * 80)

    # --------------------------------------------------
    # Initialize RAG Pipeline
    # --------------------------------------------------

    print()
    print("Initializing RAG Pipeline...")

    rag_pipeline = RAGPipeline()

    print("RAG Pipeline initialized successfully.")

    # --------------------------------------------------
    # Test 1: Direct Knowledge Query
    # --------------------------------------------------

    print()
    print("-" * 80)
    print("TEST 1: Direct Knowledge Query")
    print("-" * 80)

    question = (
        "How many casual leaves do employees get?"
    )

    result = rag_pipeline.run(
        question=question,
        history=[],
    )

    print()
    print(f"Question: {question}")
    print()
    print(f"Answer: {result['answer']}")
    print()
    print(f"Sources: {result['sources']}")

    assert result["answer"], (
        "Answer should not be empty."
    )

    assert result["sources"], (
        "Sources should not be empty."
    )

    assert any(
        source["file_name"] == "leave_policy.pdf"
        for source in result["sources"]
    ), (
        "Expected leave_policy.pdf in sources."
    )

    print()
    print("Result: PASS")

    # --------------------------------------------------
    # Test 2: Conversational Query
    # --------------------------------------------------

    print()
    print("-" * 80)
    print("TEST 2: Conversational Query")
    print("-" * 80)

    history = [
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
    ]

    question = "What about annual leave?"

    result = rag_pipeline.run(
        question=question,
        history=history,
    )

    print()
    print(f"Question: {question}")
    print()
    print(f"Answer: {result['answer']}")
    print()
    print(f"Sources: {result['sources']}")

    assert result["answer"], (
        "Conversational answer should not be empty."
    )

    assert result["sources"], (
        "Conversational query should return sources."
    )

    assert any(
        source["file_name"] == "leave_policy.pdf"
        for source in result["sources"]
    ), (
        "Expected leave_policy.pdf in conversational "
        "query sources."
    )

    print()
    print("Result: PASS")

    # --------------------------------------------------
    # Test 3: Travel Policy Query
    # --------------------------------------------------

    print()
    print("-" * 80)
    print("TEST 3: Travel Policy Query")
    print("-" * 80)

    question = (
        "What class is used for domestic flights?"
    )

    result = rag_pipeline.run(
        question=question,
        history=[],
    )

    print()
    print(f"Question: {question}")
    print()
    print(f"Answer: {result['answer']}")
    print()
    print(f"Sources: {result['sources']}")

    assert result["answer"], (
        "Answer should not be empty."
    )

    assert any(
        source["file_name"] == "travel_policy.pdf"
        for source in result["sources"]
    ), (
        "Expected travel_policy.pdf in sources."
    )

    print()
    print("Result: PASS")

    # --------------------------------------------------
    # Test 4: IT Policy Query
    # --------------------------------------------------

    print()
    print("-" * 80)
    print("TEST 4: IT Policy Query")
    print("-" * 80)

    question = (
        "What should employees do when away "
        "from their computer?"
    )

    result = rag_pipeline.run(
        question=question,
        history=[],
    )

    print()
    print(f"Question: {question}")
    print()
    print(f"Answer: {result['answer']}")
    print()
    print(f"Sources: {result['sources']}")

    assert result["answer"], (
        "Answer should not be empty."
    )

    assert any(
        source["file_name"] == "it_policy.pdf"
        for source in result["sources"]
    ), (
        "Expected it_policy.pdf in sources."
    )

    print()
    print("Result: PASS")

    # --------------------------------------------------
    # Test 5: No-Answer Handling
    # --------------------------------------------------

    print()
    print("-" * 80)
    print("TEST 5: No-Answer Handling")
    print("-" * 80)

    question = (
        "What is the company's policy for "
        "working on Mars?"
    )

    result = rag_pipeline.run(
        question=question,
        history=[],
    )

    print()
    print(f"Question: {question}")
    print()
    print(f"Answer: {result['answer']}")
    print()
    print(f"Sources: {result['sources']}")

    assert result["answer"], (
        "No-answer response should not be empty."
    )

    assert result["sources"] == [], (
        "No-answer query should return empty sources."
    )

    print()
    print("Result: PASS")

    # --------------------------------------------------
    # Final Summary
    # --------------------------------------------------

    print()
    print("=" * 80)
    print("RAG PIPELINE TEST SUMMARY")
    print("=" * 80)

    print()
    print("Test 1 - Direct Knowledge Query: PASS")
    print("Test 2 - Conversational Query: PASS")
    print("Test 3 - Travel Policy Query: PASS")
    print("Test 4 - IT Policy Query: PASS")
    print("Test 5 - No-Answer Handling: PASS")

    print()
    print("Complete RAG Pipeline Test: PASS")
    print("=" * 80)


if __name__ == "__main__":
    main()
