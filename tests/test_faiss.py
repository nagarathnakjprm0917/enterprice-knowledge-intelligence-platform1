from ekip.ingestion.pdf_loader import PDFLoaderService
from ekip.chunking.text_chunker import TextChunker
from ekip.embeddings.embedding_service import EmbeddingService
from ekip.vector_store.faiss_service import FAISSService

loader = PDFLoaderService()
chunker = TextChunker()
embedding_service = EmbeddingService()

documents = loader.load_directory("data/raw")

chunks = chunker.chunk_documents(documents)

faiss_service = FAISSService(
    embedding_service.get_embeddings()
)

vector_store = faiss_service.create_vector_store(chunks)

faiss_service.save_vector_store(vector_store)

print("FAISS index created successfully.")