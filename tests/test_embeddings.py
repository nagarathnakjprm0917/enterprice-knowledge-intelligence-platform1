from ekip.embeddings.embedding_service import EmbeddingService

service = EmbeddingService()

embeddings = service.get_embeddings()

print("Embedding model initialized successfully.")
print(embeddings)