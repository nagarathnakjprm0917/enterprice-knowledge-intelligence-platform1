from ekip.embeddings.embedding_service import EmbeddingService
from ekip.vector_store.faiss_service import FAISSService
from ekip.retrieval.retriever_service import RetrieverService


embedding_service = EmbeddingService()

faiss_service = FAISSService(
    embedding_service.get_embeddings()
)

vector_store = faiss_service.load_vector_store()

retriever = RetrieverService(vector_store)

documents = retriever.retrieve(
    "How many casual leaves are employees entitled to as per HR policy ."
)

print()

print("=" * 80)

for i, doc in enumerate(documents, start=1):

    print(f"\nDocument {i}")

    print("-" * 80)

    print(doc.page_content)

    print()

    print(doc.metadata)