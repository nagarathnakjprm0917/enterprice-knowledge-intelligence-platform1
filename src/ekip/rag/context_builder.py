from typing import List

from langchain_core.documents import Document

from ekip.logger.logging import logger


class ContextBuilder:
    """
    Responsible for converting retrieved documents
    into a context string for the LLM.
    """

    def build_context(
        self,
        documents: List[Document]
    ) -> str:
        """
        Combine retrieved documents into a single context.
        """

        if not documents:
            logger.warning(
                "No documents were retrieved."
            )

            return ""

        context_parts = []

        for document in documents:

            context_parts.append(
                document.page_content
            )

        context = "\n\n".join(
            context_parts
        )

        logger.info(
            f"Context created from {len(documents)} documents."
        )

        return context