from typing import List

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from ekip.config.settings import settings

from ekip.logger.logging import logger


class TextChunker:
    """
    Enterprise text chunking service.
    Responsible for splitting documents into smaller chunks.
    """

    def __init__(self):
        self.text_splitter = RecursiveCharacterTextSplitter( chunk_size=settings.CHUNK_SIZE,
                                                            chunk_overlap=settings.CHUNK_OVERLAP,
                                                            length_function=len,
                                                            separators=["\n\n","\n",". "," ",""] )
        logger.info("TextChunker initialized.")
        logger.info(
                f"TextChunker initialized (chunk_size={settings.CHUNK_SIZE}, chunk_overlap={settings.CHUNK_OVERLAP})")

    def chunk_documents(self,documents: List[Document]) -> List[Document]:
        """
        Split documents into smaller chunks.
        """

        logger.info("Starting document chunking...")

        chunks = self.text_splitter.split_documents(documents)

        logger.info(f"Created {len(chunks)} chunks.")

        return chunks