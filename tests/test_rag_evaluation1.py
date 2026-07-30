import json
from pathlib import Path

from ekip.pipelines.rag_pipeline import RAGPipeline


def load_evaluation_dataset():

    dataset_path = Path(
        "tests/data/rag_evaluation.json"
    )

    with open(
        dataset_path,
        "r",
        encoding="utf-8",
    ) as file:

        return json.load(file)


def main():

    print()
    print("=" * 80)
    print("EKIP RAG EVALUATION")
    print("=" * 80)

    # --------------------------------------------------
    # Initialize RAG Pipeline
    # --------------------------------------------------

    rag_pipeline = RAGPipeline()

    # --------------------------------------------------
    # Load Evaluation Dataset
    # --------------------------------------------------

    evaluation_data = (
        load_evaluation_dataset()
    )

    total_questions = len(
        evaluation_data
    )

    answer_passed = 0
    citation_passed = 0
    no_answer_passed = 0

    # --------------------------------------------------
    # Evaluate Questions
    # --------------------------------------------------

    for index, item in enumerate(
        evaluation_data,
        start=1,
    ):

        question = item[
            "question"
        ]

        expected_file = item[
            "expected_file"
        ]

        expected_keywords = item[
            "expected_keywords"
        ]

        expected_answer_type = item[
            "expected_answer_type"
        ]

        print()
        print("-" * 80)

        print(
            f"TEST {index}"
        )

        print(
            f"Question: {question}"
        )

        # --------------------------------------------------
        # Run RAG Pipeline
        # --------------------------------------------------

        result = rag_pipeline.run(
            question=question,
            history=[],
        )

        answer = result.get(
            "answer",
            "",
        )

        sources = result.get(
            "sources",
            [],
        )

        print()
        print(
            f"Answer: {answer}"
        )

        print()
        print(
            f"Sources: {sources}"
        )

        # --------------------------------------------------
        # Check Answer
        # --------------------------------------------------

        answer_lower = answer.lower()

        if expected_answer_type == "no_answer":

            no_answer_phrases = [
                "could not find",
                "couldn't find",
                "not found",
                "no relevant information",
                "cannot find",
            ]

            if any(
                phrase in answer_lower
                for phrase in no_answer_phrases
            ):

                print(
                    "No-Answer Check: PASS"
                )

                no_answer_passed += 1

            else:

                print(
                    "No-Answer Check: FAIL"
                )

        else:

            matched_keywords = []

            for keyword in expected_keywords:

                if (
                    keyword.lower()
                    in answer_lower
                ):

                    matched_keywords.append(
                        keyword
                    )

            if len(
                matched_keywords
            ) == len(
                expected_keywords
            ):

                print(
                    "Answer Check: PASS"
                )

                answer_passed += 1

            else:

                print(
                    "Answer Check: FAIL"
                )

                print(
                    f"Expected Keywords: "
                    f"{expected_keywords}"
                )

                print(
                    f"Matched Keywords: "
                    f"{matched_keywords}"
                )

        # --------------------------------------------------
        # Check Source Citation
        # --------------------------------------------------

        if expected_file is None:

            print(
                "Citation Check: SKIPPED"
            )

        else:

            retrieved_files = [

                source.get(
                    "file_name",
                    "",
                )

                for source in sources

            ]

            if expected_file in retrieved_files:

                print(
                    "Citation Check: PASS"
                )

                citation_passed += 1

            else:

                print(
                    "Citation Check: FAIL"
                )

                print(
                    f"Expected File: "
                    f"{expected_file}"
                )

                print(
                    f"Retrieved Files: "
                    f"{retrieved_files}"
                )

    # --------------------------------------------------
    # Calculate Metrics
    # --------------------------------------------------

    answer_tests = sum(
        1
        for item in evaluation_data
        if item[
            "expected_answer_type"
        ] == "answer"
    )

    no_answer_tests = sum(
        1
        for item in evaluation_data
        if item[
            "expected_answer_type"
        ] == "no_answer"
    )

    citation_tests = sum(
        1
        for item in evaluation_data
        if item[
            "expected_file"
        ] is not None
    )

    answer_accuracy = (
        answer_passed
        / answer_tests
        * 100
        if answer_tests
        else 0
    )

    citation_accuracy = (
        citation_passed
        / citation_tests
        * 100
        if citation_tests
        else 0
    )

    no_answer_accuracy = (
        no_answer_passed
        / no_answer_tests
        * 100
        if no_answer_tests
        else 0
    )

    # --------------------------------------------------
    # Evaluation Summary
    # --------------------------------------------------

    print()
    print("=" * 80)

    print(
        "EVALUATION SUMMARY"
    )

    print("=" * 80)

    print(
        f"Total Questions: "
        f"{total_questions}"
    )

    print(
        f"Answer Accuracy: "
        f"{answer_accuracy:.2f}%"
    )

    print(
        f"Citation Accuracy: "
        f"{citation_accuracy:.2f}%"
    )

    print(
        f"No-Answer Accuracy: "
        f"{no_answer_accuracy:.2f}%"
    )

    print("=" * 80)


if __name__ == "__main__":

    main()