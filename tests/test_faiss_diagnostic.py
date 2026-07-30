from ekip.embeddings.embedding_service import EmbeddingService
from ekip.vector_store.faiss_service import FAISSService


def run_query(vector_store, query):

    print()
    print("=" * 80)
    print(f"QUERY: {query}")
    print("=" * 80)

    results = vector_store.similarity_search_with_score(
        query,
        k=5,
    )

    for i, (doc, score) in enumerate(
        results,
        start=1,
    ):

        print()
        print("-" * 80)
        print(f"RESULT {i}")
        print("-" * 80)

        print(f"Score: {score}")

        print(
            f"Content: "
            f"{doc.page_content[:300]}"
        )

        print(
            f"Metadata: "
            f"{doc.metadata}"
        )


def main():

    print()
    print("=" * 80)
    print("FAISS SCORE COMPARISON")
    print("=" * 80)

    # --------------------------------------------------
    # Load embedding model
    # --------------------------------------------------

    print()
    print("Loading embedding model...")

    embedding_service = EmbeddingService()

    embedding_model = (
        embedding_service.get_embeddings()
    )

    # --------------------------------------------------
    # Load FAISS vector store
    # --------------------------------------------------

    print()
    print("Loading FAISS vector store...")

    faiss_service = FAISSService(
        embedding_model
    )

    vector_store = (
        faiss_service.load_vector_store()
    )

    print(
        "FAISS vector store loaded."
    )

    # --------------------------------------------------
    # Query A - Valid Query
    # --------------------------------------------------

    valid_query = (
        "What class is used for domestic flights?"
    )

    run_query(
        vector_store,
        valid_query,
    )

    # --------------------------------------------------
    # Query B - Invalid Query
    # --------------------------------------------------

    invalid_query = (
        "What is the company's policy "
        "for working on Mars?"
    )

    run_query(
        vector_store,
        invalid_query,
    )


if __name__ == "__main__":
    main()