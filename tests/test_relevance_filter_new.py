from ekip.embeddings.embedding_service import EmbeddingService
from ekip.vector_store.faiss_service import FAISSService
from ekip.retrieval.retriever_service import RetrieverService


def main():

    print()
    print("=" * 80)
    print("RELEVANCE THRESHOLD TEST")
    print("=" * 80)

    # ------------------------------------------------
    # Load embedding model
    # ------------------------------------------------

    embedding_service = EmbeddingService()

    embedding_model = (
        embedding_service.get_embeddings()
    )

    # ------------------------------------------------
    # Load FAISS vector store
    # ------------------------------------------------

    faiss_service = FAISSService(
        embedding_model
    )

    vector_store = (
        faiss_service.load_vector_store()
    )

    # ------------------------------------------------
    # Initialize Retriever
    # ------------------------------------------------

    retriever_service = RetrieverService(
        vector_store
    )

    # ------------------------------------------------
    # Test queries
    # ------------------------------------------------

    queries = [

        "How many casual leaves do employees get?",

        "What are the office working hours?",

        "What class is used for domestic flights?",

        "How should employees keep their passwords secure?",

        "What is the company's policy for working on Mars?",
    ]

    # ------------------------------------------------
    # Execute tests
    # ------------------------------------------------

    for index, query in enumerate(
        queries,
        start=1,
    ):

        print()
        print("-" * 80)

        print(
            f"TEST {index}"
        )

        print(
            f"Query: {query}"
        )

        documents = (
            retriever_service
            .retrieve_relevant_documents(
                query=query,
                k=5,
            )
        )

        print()

        print(
            f"Relevant Documents Returned: "
            f"{len(documents)}"
        )

        if documents:

            print(
                "RESULT: RELEVANT DOCUMENTS FOUND"
            )

            for document in documents:

                print(
                    f"File: "
                    f"{document.metadata.get('file_name', 'Unknown')}"
                )

                print(
                    f"Page: "
                    f"{document.metadata.get('page_number', 'Unknown')}"
                )

                print(
                    f"Content: "
                    f"{document.page_content[:200]}"
                )

                print()

        else:

            print(
                "RESULT: NO RELEVANT DOCUMENTS FOUND"
            )

    print()
    print("=" * 80)
    print("RELEVANCE THRESHOLD TEST COMPLETED")
    print("=" * 80)


if __name__ == "__main__":

    main()
