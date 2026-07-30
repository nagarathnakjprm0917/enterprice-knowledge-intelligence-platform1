from langchain_huggingface import HuggingFaceEmbeddings

from ekip.config.settings import settings
from ekip.logger.logging import logger


class EmbeddingService:
    """
    Enterprise embedding service.
    Responsible for generating embeddings.
    """

    def __init__(self):

        logger.info(
            f"Loading embedding model: {settings.EMBEDDING_MODEL}"
        )

        self.embedding_model = HuggingFaceEmbeddings(
            model_name=settings.EMBEDDING_MODEL
        )

        logger.info("Embedding model loaded successfully.")
    
    def get_embeddings(self):
        """
        Return the embedding model instance.
        """
        return self.embedding_model