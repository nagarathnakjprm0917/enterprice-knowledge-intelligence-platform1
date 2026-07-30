from ekip.embeddings.embedding_service import EmbeddingService
from ekip.vector_store.faiss_service import FAISSService
from ekip.retrieval.retriever_service import RetrieverService


def main():

    print()
    print("=" * 80)
    print("RELEVANCE THRESHOLD TEST")
    print("=" * 80)

    # Load embedding model
    embedding_service = EmbeddingService()

    embedding_model = embedding_service.get_embeddings()

    # Load FAISS vector store
    faiss_service = FAISSService(embedding_model)

    vector_store = faiss_service.load_vector_store()

    # Initialize Retriever
    retriever_service = RetrieverService(vector_store)

    # Test queries
    queries = [
        "How many casual leaves do employees get?",
        "What are the office working hours?",
        "What class is used for domestic flights?",
        "What is the company's policy for working on Mars?",
    ]

    # Run tests
    for query in queries:

        print()
        print("-" * 80)
        print(f"QUERY: {query}")
        print("-" * 80)

        documents = retriever_service.retrieve_relevant_documents(
            query=query
        )

        print(
            f"Relevant documents found: {len(documents)}"
        )

        if documents:

            print("STATUS: RELEVANT")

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
                    f"{document.page_content[:150]}"
                )

        else:

            print("STATUS: NO RELEVANT DOCUMENTS FOUND")


if __name__ == "__main__":
    main()