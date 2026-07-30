from ekip.embeddings.embedding_service import EmbeddingService
from ekip.vector_store.faiss_service import FAISSService
from ekip.retrieval.retriever_service import RetrieverService

embedding_service = EmbeddingService()

faiss_service = FAISSService(
    embedding_service.get_embeddings()
)

vector_store = faiss_service.load_vector_store()

retriever_service = RetrieverService(vector_store)

retriever = retriever_service.get_retriever()

print("Retriever created successfully.")
print(retriever)