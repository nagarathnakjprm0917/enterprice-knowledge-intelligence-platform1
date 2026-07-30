from ekip.config.settings import settings
from ekip.logger.logging import logger


class RetrieverService:
    """
    Enterprise Retriever Service.
    Responsible for creating retrievers from the vector store.
    """

    def __init__(self, vector_store):

        self.vector_store = vector_store

        logger.info("RetrieverService initialized.")

    def get_retriever(self):
        """
        Create a LangChain retriever.
        """

        logger.info("Creating retriever...")

        retriever = self.vector_store.as_retriever(
            search_type=settings.SEARCH_TYPE, search_kwargs={"k": settings.TOP_K})

        logger.info(f"Retriever created (Top-K={settings.TOP_K})")

        return retriever
    def retrieve(self, query: str):
        """
        Retrieve relevant documents.
        """

        logger.info(f"Searching for: {query}")

        retriever = self.get_retriever()

        documents = retriever.invoke(query)

        logger.info(
            f"Retrieved {len(documents)} documents."
        )

        return documents
    
    def retrieve_by_metadata(self,query: str,metadata_filter: dict):
        """
        Retrieve documents using metadata filters.
        """

        logger.info(f"Searching with metadata filter: {metadata_filter}")

        results = self.vector_store.similarity_search(
            query=query,
            k=5,
            filter=metadata_filter
        )

        logger.info(f"Retrieved {len(results)} filtered documents.")

        return results

    def retrieve_with_scores(
        self,
        query: str,
        k: int = None,
    ):
        """
        Retrieve relevant documents along with
        their FAISS similarity distance scores.
        """

        if k is None:
            k = settings.TOP_K

        logger.info(
            f"Searching with scores: {query}"
        )

        results = (
            self.vector_store
            .similarity_search_with_score(
                query=query,
                k=k,
            )
        )

        logger.info(
            f"Retrieved {len(results)} "
            f"documents with scores."
        )

        for document, score in results:

            logger.info(
                f"Source: "
                f"{document.metadata.get('file_name', 'Unknown')} | "
                f"Page: "
                f"{document.metadata.get('page_number', 'Unknown')} | "
                f"Score: {score}"
            )

        return results
    def retrieve_relevant_documents(
        self,
        query: str,
        k: int = None,
    ):
        """
        Retrieve documents using FAISS similarity distance.

        A document is considered relevant when 
        its FAISS distance score is below the 
        configured relevance threshold.

        Lower FAISS distance means better similarity.
        """

        if k is None:
            k = settings.TOP_K

        logger.info(
            f"Retrieving documents for query: {query}"
        )

        results = (
            self.vector_store
            .similarity_search_with_score(
                query=query,
                k=k,
            )
        )

        if not results:

            logger.info(
                "No documents returned from FAISS."
            )

            return []

        threshold = (
            settings.RELEVANCE_SCORE_THRESHOLD
        )

        relevant_documents = [] 

        for document, score in results:
             
            file_name = document.metadata.get( "file_name", "Unknown", ) 
            page_number = document.metadata.get( "page_number", "Unknown", ) 
            logger.info( 
                f"Retrieved: {file_name} | " 
                f"Page: {page_number} | "
                f"Score: {score}" 
            )
            if score <= threshold: 
                relevant_documents.append( document ) 
                logger.info( 
                    f"Document accepted. " 
                    f"Score {score} <= " 
                    f"threshold {threshold}" 
                )

            else: 
                logger.info( 
                    f"Document rejected. " 
                    f"Score {score} > " 
                    f"threshold {threshold}" 
                ) 
        logger.info( f"Relevant documents: " f"{len(relevant_documents)}" ) 
        return relevant_documents