from ekip.embeddings.embedding_service import EmbeddingService
from ekip.vector_store.faiss_service import FAISSService
from ekip.retrieval.retriever_service import RetrieverService
from ekip.logger.logging import logger


class RetrievalPipeline:
    """
    Enterprise Retrieval Pipeline.

    Responsible for:
    - Loading the vector store
    - Creating the retriever
    - Executing document retrieval
    """

    def __init__(self):

        self.embedding_service = EmbeddingService()

        self.faiss_service = FAISSService(
            self.embedding_service.get_embeddings()
        )

    def run(self, query: str):

        logger.info("=" * 60)
        logger.info("Starting Retrieval Pipeline")
        logger.info("=" * 60)
           # Step 1: Load FAISS vector store

        vector_store = self.faiss_service.load_vector_store()

            # Step 2: Create RetrieverService

        retriever_service = RetrieverService(vector_store)

             # Step 3: Retrieve relevant documents

        
        documents = (
            retriever_service
            .retrieve_relevant_documents(
                query=query
            )
        )

        

        logger.info(
            f"Retrieved {len(documents)} document(s)."
        )

        logger.info("=" * 60)
        logger.info("Retrieval Pipeline Completed")
        logger.info("=" * 60)

        return documents