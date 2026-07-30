from ekip.pipelines.rag_pipeline import RAGPipeline

def run_rag_evaluation(pipeline: RAGPipeline,question: str,expected_keywords: list,):
    """
    Run one RAG evaluation case.
    """
    result = pipeline.run(question)

    print()
    print("=" * 80)
    print("QUESTION")
    print("=" * 80)
    print(question)

    print()
    print("=" * 80)
    print("ANSWER")
    print("=" * 80)
    print(result["answer"])

    print()
    print("=" * 80)
    print("SOURCES")
    print("=" * 80)
    print(result["sources"])

    answer_lower = result["answer"].lower()

    for keyword in expected_keywords:

        assert keyword.lower() in answer_lower, (
            f"Expected keyword '{keyword}' "
            f"not found in answer."
        )

    print()
    print("Evaluation Passed")
    

def test_rag_question():
    """
    Pytest test for the RAG pipeline.
    """
    pipeline = RAGPipeline()

    test_cases = [

        {
            "question": (
                "How many casual leaves "
                "are employees entitled to?"
            ),
            "expected_keywords": [
                "6",
                "casual",
                "leave",
            ],
        },

        {
            "question": (
                "Who needs to approve "
                "a leave request?"
            ),
            "expected_keywords": [
                "manager",
            ],
        },

        {
            "question": (
                "What is the password policy?"
            ),
            "expected_keywords": [
                "password",
            ],
        },
    ]

    for test_case in test_cases:

        run_rag_evaluation(
            pipeline=pipeline,
            question=test_case["question"],
            expected_keywords=test_case["expected_keywords"],
        )

if __name__ == "__main__":
    test_rag_question(
        question=(
            "How many casual leaves are "
            "employees entitled to?"
        ),
        expected_keywords=[
            "12",
            "casual",
            "leave",
        ],
    )
