from ekip.embeddings.embedding_service import EmbeddingService
from ekip.vector_store.faiss_service import FAISSService
from ekip.retrieval.retriever_service import RetrieverService

embedding_service = EmbeddingService()

faiss_service = FAISSService(
    embedding_service.get_embeddings()
)

vector_store = faiss_service.load_vector_store()

retriever = RetrieverService(vector_store)

documents = retriever.retrieve_by_metadata(
    query="leave policy",
    metadata_filter={
        "department": "HR"
    }
)

for i, doc in enumerate(documents, start=1):

    print("=" * 70)

    print(doc.metadata)

    print()

    print(doc.page_content)