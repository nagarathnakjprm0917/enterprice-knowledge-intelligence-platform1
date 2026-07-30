from typing import List, Dict, Optional

from ekip.pipelines.retrieval_pipeline import (
    RetrievalPipeline,
)

from ekip.pipelines.llm_pipeline import (
    LLMPipeline,
)

from ekip.rag.context_builder import (
    ContextBuilder,
)

from ekip.rag.query_rewriter import (
    QueryRewriter,
)

from ekip.rag.source_citation import (
    SourceCitationService,
)
from ekip.logger.logging import logger


class RAGPipeline:
    """
    Conversational Retrieval-Augmented Generation pipeline.
    """

    def __init__(self):

        self.retrieval_pipeline = (
            RetrievalPipeline()
        )

        self.context_builder = (
            ContextBuilder()
        )

        self.source_citation_service = (
            SourceCitationService()
        )

        self.llm_pipeline = (
            LLMPipeline()
        )

        self.query_rewriter = (
            QueryRewriter()
        )

        logger.info(
            "Conversational RAG Pipeline "
            "initialized successfully."
        )

    def run(
        self,
        question: str,
        history: Optional[
            List[Dict[str, str]]
        ] = None,
    ) -> dict:

        logger.info(
            f"Original user question: {question}"
        )

        if history is None:
            history = []

        # --------------------------------------------------
        # Step 1: Rewrite conversational question
        # --------------------------------------------------

        standalone_question = (
            self.query_rewriter.rewrite(
                question=question,
                history=history,
            )
        )

        print(
            "\n========== QUERY REWRITING DEBUG =========="
        )
        print(
            "Original Question:",
            question,
        )
        print(
            "History:",
            history,
        )
        print(
            "Rewritten Question:",
            standalone_question,
        )
        print(
            "===========================================\n"
        )

        logger.info(
            f"Standalone question: "
            f"{standalone_question}"
        )

        # --------------------------------------------------
        # Step 2: Retrieve relevant documents
        # --------------------------------------------------

        documents = (
            self.retrieval_pipeline
            .run(
                query=standalone_question
            )
        )

        logger.info(
            f"Retrieved {len(documents)} documents."
        )

        # --------------------------------------------------
        # Step 3: Handle no retrieved documents
        # --------------------------------------------------

        if not documents:

            logger.info(
                "No relevant documents found."
            )

            return {
                "answer": (
                    "I couldn't find relevant information "
                    "in the enterprise knowledge base."
                ),
                "sources": [],
            }

        # --------------------------------------------------
        # Step 4: Build context
        # --------------------------------------------------

        context = (
            self.context_builder.build_context(
                documents
            )
        )

        # --------------------------------------------------
        # Step 5: Generate answer
        # --------------------------------------------------

        answer = self.llm_pipeline.run(
            question=standalone_question,
            context=context,
        )

        logger.info(
            f"Generated answer: {answer}"
        )

        # --------------------------------------------------
        # Step 6: Detect no-answer response
        # --------------------------------------------------

        no_answer_indicators = [
            "i couldn't find",
            "i could not find",
            "couldn't find relevant information",
            "could not find relevant information",
            "i don't know",
            "i do not know",
            "not found in the provided documents",
            "not available in the provided documents",
            "no relevant information",
            "cannot find the answer",
            "could not find the answer",
        ]

        normalized_answer = (
            answer.strip().lower()
        )

        is_no_answer = any(
            indicator in normalized_answer
            for indicator in no_answer_indicators
        )

        # --------------------------------------------------
        # Step 7: Generate source citations
        # --------------------------------------------------

        if is_no_answer:

            logger.info(
                "LLM could not answer from the "
                "provided context. Returning no sources."
            )

            sources = []

        else:

            sources = (
                self.source_citation_service
                .extract_sources(
                    documents
                )
            )

        # --------------------------------------------------
        # Step 8: Return final response
        # --------------------------------------------------

        logger.info(
            "Conversational RAG completed."
        )

        return {
            "answer": answer,
            "sources": sources,
        }
