from ekip.chunking.text_chunker import TextChunker
from ekip.embeddings.embedding_service import EmbeddingService
from ekip.vector_store.faiss_service import FAISSService
from ekip.logger.logging import logger


class EmbeddingPipeline:
    """
    Enterprise Embedding Pipeline.

    Responsible for:
    - Chunking documents
    - Creating embeddings
    - Building the FAISS index
    - Saving the vector store
    """

    def __init__(self):

        self.chunker = TextChunker()

        self.embedding_service = EmbeddingService()

        self.faiss_service = FAISSService(
            self.embedding_service.get_embeddings()
        )

    def run(self, documents):

        logger.info("=" * 60)
        logger.info("Starting Embedding Pipeline")
        logger.info("=" * 60)

        # Step 1 - Chunk documents
        chunks = self.chunker.chunk_documents(documents)

        logger.info(f"Generated {len(chunks)} chunks.")

        # Step 2 - Build FAISS index
        vector_store = self.faiss_service.create_vector_store(chunks)

        # Step 3 - Save index
        self.faiss_service.save_vector_store(vector_store)

        logger.info("=" * 60)
        logger.info("Embedding Pipeline Completed Successfully")
        logger.info("=" * 60)

        return vector_store