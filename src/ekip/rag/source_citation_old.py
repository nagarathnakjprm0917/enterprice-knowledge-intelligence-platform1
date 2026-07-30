from typing import List, Dict

from langchain_core.documents import Document

from ekip.logger.logging import logger


class SourceCitationService:
    """
    Extracts clean source citation information
    from retrieved documents.
    """

    def extract_sources(
        self,
        documents: List[Document],
    ) -> List[Dict]:

        sources = []

        for document in documents:

            metadata = document.metadata

            file_name = metadata.get(
                "file_name",
                metadata.get(
                "document_name",
                "Unknown",
                ),
            )

            page_number = metadata.get(
                "page_number",
                metadata.get(
                    "page",
                    0,
                ) + 1,
            )

            source = {
                "file_name": file_name,
                "page_number": page_number,
            }

            if source not in sources:

                sources.append(source)

        logger.info(
            f"Extracted {len(sources)} "
            f"unique source(s)."
        )

        return sources