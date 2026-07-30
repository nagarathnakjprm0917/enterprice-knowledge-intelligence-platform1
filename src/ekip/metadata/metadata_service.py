from datetime import datetime, timezone
from pathlib import Path
from typing import List
from uuid import uuid4

from langchain_core.documents import Document
from ekip.config.constants import DEPARTMENT_MAPPING,DOCUMENT_TYPE_MAPPING

from ekip.logger.logging import logger


class MetadataService:
    """
    Enterprise Metadata Enrichment Service.
    Responsible for enriching LangChain documents with enterprise metadata.
    """

    def _generate_document_id(self) -> str:
        """
        Generate a globally unique document ID.
        """
        return str(uuid4())
    def _detect_department(self, filename: str) -> str:
        """
        Detect department based on filename.
        """

        filename = filename.lower()

        for keyword, department in DEPARTMENT_MAPPING.items():

            if keyword in filename:
               return department

        return "General"
    def _detect_document_type(self, filename: str) -> str:
         """
         Detect document type based on filename.
         """

         filename = filename.lower()

         for keyword, doc_type in DOCUMENT_TYPE_MAPPING.items():

            if keyword in filename:
                return doc_type

         return "General Document"
    def _processing_timestamp(self) -> str:
        """
        Generate the current UTC timestamp in ISO 8601 format.
        """
        return datetime.now(timezone.utc).isoformat()
    
    def attach_metadata(self, document: Document) -> Document:
        """
        Attach enterprise metadata to a single document.
        """

        source = document.metadata.get("source", "")
        filename = Path(source).name

        document.metadata.update(
            {
                "document_id": self._generate_document_id(),
                "document_name": filename,
                "department": self._detect_department(filename),
                "document_type": self._detect_document_type(filename),
                "version": "1.0",
                "uploaded_by": "System",
                "processing_timestamp": self._processing_timestamp(),
                "status": "Processed",
            }
        )

        return document
    def enrich_documents(self,documents: List[Document]) -> List[Document]:
            """
            Enrich LangChain documents with enterprise metadata.
            """
            logger.info("Starting metadata enrichment...")
            for document in documents:
                self.attach_metadata(document)
                
            logger.info(f"Metadata enrichment completed for {len(documents)} documents.")
            return documents
