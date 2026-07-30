import json
from pathlib import Path

from ekip.embeddings.embedding_service import (
    EmbeddingService,
)

from ekip.vector_store.faiss_service import (
    FAISSService,
)

from ekip.retrieval.retriever_service import (
    RetrieverService,
)


def load_evaluation_dataset():

    dataset_path = Path(
        "tests/data/retrieval_evaluation.json"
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
    print("RETRIEVAL EVALUATION")
    print("=" * 80)

    # -----------------------------------------
    # Load embedding model
    # -----------------------------------------

    embedding_service = EmbeddingService()

    embedding_model = (
        embedding_service.get_embeddings()
    )

    # -----------------------------------------
    # Load FAISS vector store
    # -----------------------------------------

    faiss_service = FAISSService(
        embedding_model
    )

    vector_store = (
        faiss_service.load_vector_store()
    )

    # -----------------------------------------
    # Initialize Retriever
    # -----------------------------------------

    retriever_service = RetrieverService(
        vector_store
    )

    # -----------------------------------------
    # Load evaluation dataset
    # -----------------------------------------

    evaluation_data = (
        load_evaluation_dataset()
    )

    total_questions = len(
        evaluation_data
    )

    passed = 0
    failed = 0

    # -----------------------------------------
    # Evaluate each question
    # -----------------------------------------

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

        print()
        print("-" * 80)

        print(
            f"TEST {index}"
        )

        print(
            f"Question: {question}"
        )

        print(
            f"Expected File: {expected_file}"
        )

        # -----------------------------------------
        # Retrieve documents with scores
        # -----------------------------------------

        results = (
            retriever_service
            .retrieve_with_scores(
                query=question,
                k=5,
            )
        )

        # -----------------------------------------
        # Store retrieved information
        # -----------------------------------------

        retrieved_contents = []

        retrieved_files = []

        retrieved_pages = []

        # -----------------------------------------
        # Display retrieval results
        # -----------------------------------------

        for document, score in results:

            content = document.page_content

            retrieved_contents.append(
                content
            )

            # Get source filename
            source = document.metadata.get(
                "source",
                ""
            )

            file_name = Path(
                source
            ).name

            retrieved_files.append(
                file_name
            )

            # Get page number
            page_number = document.metadata.get(
                "page"
            )

            if page_number is not None:

                # PyPDFLoader page numbers
                # start from 0, so convert to 1-based
                page_number = (
                    page_number + 1
                )

            retrieved_pages.append(
                page_number
            )

            print(
                f"Score: {score}"
            )

            print(
                f"File: {file_name}"
            )

            print(
                f"Page: {page_number}"
            )

            print(
                f"Content Preview: "
                f"{content[:150]}"
            )

        # -----------------------------------------
        # Keyword evaluation
        # -----------------------------------------

        combined_content = (
            " ".join(
                retrieved_contents
            ).lower()
        )

        matched_keywords = []

        for keyword in expected_keywords:

            if (
                keyword.lower()
                in combined_content
            ):

                matched_keywords.append(
                    keyword
                )

        keyword_passed = (
            len(matched_keywords)
            == len(expected_keywords)
        )

        # -----------------------------------------
        # Expected document evaluation
        # -----------------------------------------

        file_passed = (
            expected_file
            in retrieved_files
        )

        # -----------------------------------------
        # Final test result
        # -----------------------------------------

        if (
            keyword_passed
            and file_passed
        ):

            print()
            print(
                "Result: PASS"
            )

            passed += 1

        else:

            print()
            print(
                "Result: FAIL"
            )

            if not file_passed:

                print(
                    f"Expected file "
                    f"'{expected_file}' "
                    f"was not retrieved."
                )

            if not keyword_passed:

                print(
                    f"Matched Keywords: "
                    f"{matched_keywords}"
                )

                print(
                    f"Expected Keywords: "
                    f"{expected_keywords}"
                )

            failed += 1

        print(
            f"Retrieved Files: "
            f"{retrieved_files}"
        )

    # -----------------------------------------
    # Calculate accuracy
    # -----------------------------------------

    accuracy = (
        passed
        / total_questions
    ) * 100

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
        f"Passed: {passed}"
    )

    print(
        f"Failed: {failed}"
    )

    print(
        f"Retrieval Accuracy: "
        f"{accuracy:.2f}%"
    )

    print("=" * 80)


if __name__ == "__main__":

    main()
