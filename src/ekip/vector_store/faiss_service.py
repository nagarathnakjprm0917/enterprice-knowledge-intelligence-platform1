from pathlib import Path

from langchain_community.vectorstores import FAISS

from ekip.config.settings import settings
from ekip.logger.logging import logger


class FAISSService:
    """
    Enterprise FAISS Vector Store Service.
    Responsible for creating, saving, and loading FAISS indexes.
    """

    def __init__(self, embedding_model):

        self.embedding_model = embedding_model

        self.vector_store_path = Path(settings.VECTOR_STORE_PATH)

        self.vector_store_path.mkdir(parents=True, exist_ok=True)

        logger.info(
            f"Vector store path: {self.vector_store_path}"
        )

    def create_vector_store(self, documents):
        """
        Create a FAISS vector store from documents.
        """

        logger.info("Creating FAISS vector store...")

        vector_store = FAISS.from_documents(documents,self.embedding_model)

        logger.info("FAISS vector store created.")

        return vector_store
    def save_vector_store(self, vector_store):
        """
        Save the FAISS index locally.
        """

        vector_store.save_local(str(self.vector_store_path))

        logger.info("FAISS vector store saved successfully.")

    def load_vector_store(self):
        """
        Load an existing FAISS index.
        """

        logger.info("Loading FAISS vector store...")

        vector_store = FAISS.load_local(
            str(self.vector_store_path),
            self.embedding_model,
            allow_dangerous_deserialization=True )

        logger.info("FAISS vector store loaded.")

        return vector_store