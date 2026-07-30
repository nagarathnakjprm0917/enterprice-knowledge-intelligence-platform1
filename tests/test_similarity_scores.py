from ekip.embeddings.embedding_service import (
    EmbeddingService,
)

from ekip.vector_store.faiss_service import (
    FAISSService,
)

from ekip.retrieval.retriever_service import (
    RetrieverService,
)


def main():

    # --------------------------------------------------
    # Step 1: Load embedding model
    # --------------------------------------------------

    embedding_service = EmbeddingService()

    embedding_model = (
        embedding_service.get_embeddings()
    )


    # --------------------------------------------------
    # Step 2: Initialize FAISS service
    # --------------------------------------------------

    faiss_service = FAISSService(
        embedding_model
    )


    # --------------------------------------------------
    # Step 3: Load existing FAISS index
    # --------------------------------------------------

    vector_store = (
        faiss_service.load_vector_store()
    )


    # --------------------------------------------------
    # Step 4: Initialize Retriever Service
    # --------------------------------------------------

    retriever_service = RetrieverService(
        vector_store
    )


    # --------------------------------------------------
    # Step 5: Test query
    # --------------------------------------------------

    query = (
         "What is the company's policy "
         "for working on Mars?"
    )


    # --------------------------------------------------
    # Step 6: Retrieve documents with scores
    # --------------------------------------------------

    results = (
        retriever_service
        .retrieve_with_scores(
            query=query,
            k=5,
        )
    )


    # --------------------------------------------------
    # Step 7: Display results
    # --------------------------------------------------

    print()

    print("=" * 80)

    print(
        "SIMILARITY SEARCH RESULTS"
    )

    print("=" * 80)

    print()

    print(
        f"Query: {query}"
    )

    print()

    for index, (
        document,
        score,
    ) in enumerate(
        results,
        start=1,
    ):

        print(
            "-" * 80
        )

        print(
            f"RESULT {index}"
        )

        print(
            f"Score: {score}"
        )

        print("File:", document.metadata.get("file_name", "Unknown"))

        print("Page:", document.metadata.get("page_number", "Unknown"))

        print()

        print(
            "Content:"
        )

        print(
            document.page_content[:300]
        )

        print()


if __name__ == "__main__":

    main()