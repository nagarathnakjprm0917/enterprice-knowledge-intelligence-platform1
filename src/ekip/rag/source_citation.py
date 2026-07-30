from typing import List, Dict

from langchain_core.documents import Document

from ekip.logger.logging import logger


class SourceCitationService:

    def extract_sources(
        self,
        documents: List[Document],
    ) -> List[Dict]:

        sources = []

        for document in documents:

            metadata = document.metadata

            logger.info(
                f"DOCUMENT METADATA BEFORE CITATION: {metadata}"
            )

            file_name = (
                metadata.get("file_name")
                or metadata.get("document_name")
                or metadata.get("source")
                or "Unknown"
            )

            page_number = (
                metadata.get("page_number")
                or metadata.get("page")
                or 0
            )

            # PyPDFLoader page is zero-based
            if "page_number" not in metadata:
                page_number = page_number + 1

            source = {
                "file_name": file_name,
                "page_number": page_number,
            }

            logger.info(
                f"EXTRACTED SOURCE: {source}"
            )

            if source not in sources:
                sources.append(source)

        logger.info(
            f"FINAL SOURCES: {sources}"
        )

        return sources