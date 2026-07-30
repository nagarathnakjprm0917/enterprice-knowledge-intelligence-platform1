from ekip.embeddings.embedding_service import (
    EmbeddingService,
)

from ekip.vector_store.faiss_service import (
    FAISSService,
)

from ekip.retrieval.retriever_service import (
    RetrieverService,
)


def test_query(
    retriever_service,
    query,
):

    print()
    print("=" * 80)

    print(
        f"QUERY: {query}"
    )

    print("=" * 80)

    documents = (
        retriever_service
        .retrieve_relevant_documents(
            query=query,
            k=5,
        )
    )

    print()

    print(
        f"Relevant documents found: "
        f"{len(documents)}"
    )

    print()

    for index, document in enumerate(
        documents,
        start=1,
    ):

        print(
            f"RESULT {index}"
        )

        print(
            "File: ",
            document.metadata.get(
                'file_name',
                'Unknown'
            )
        )

        print(
            "Page: ",
            document.metadata.get(
                'page_number',
                'Unknown'
            )
        )

        print(
            "Content:"
        )

        print(
            document.page_content[:200]
        )

        print()


def main():

    embedding_service = (
        EmbeddingService()
    )

    embedding_model = (
        embedding_service
        .get_embeddings()
    )

    faiss_service = (
        FAISSService(
            embedding_model
        )
    )

    vector_store = (
        faiss_service
        .load_vector_store()
    )

    retriever_service = (
        RetrieverService(
            vector_store
        )
    )

    # Test 1: Relevant question

    test_query(
        retriever_service,
        "How many casual leaves "
        "do employees get?",
    )

    # Test 2: Irrelevant question

    test_query(
        retriever_service,
        "What is the company's policy "
        "for working on Mars?",
    )


if __name__ == "__main__":

    main()