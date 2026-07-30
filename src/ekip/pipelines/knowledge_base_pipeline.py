from ekip.logger.logging import logger
from ekip.pipelines.document_ingestion_pipeline import (
    DocumentIngestionPipeline,
)
from ekip.pipelines.embedding_pipeline import (
    EmbeddingPipeline,
)


class KnowledgeBasePipeline:
    """
    Master pipeline responsible for building
    the enterprise knowledge base.
    """

    def __init__(self):

        self.ingestion_pipeline = DocumentIngestionPipeline()

        self.embedding_pipeline = EmbeddingPipeline()

    def run(self):

        logger.info("=" * 60)
        logger.info("Starting Knowledge Base Pipeline")
        logger.info("=" * 60)

        # Step 1 - Process documents
        processed_documents = self.ingestion_pipeline.run()

        logger.info(f"Processed {len(processed_documents)} document(s).")

        # Step 2 - Build vector store
        vector_store = self.embedding_pipeline.run(processed_documents)

        logger.info("=" * 60)
        logger.info("Knowledge Base Pipeline Completed")
        logger.info("=" * 60)

        return vector_store