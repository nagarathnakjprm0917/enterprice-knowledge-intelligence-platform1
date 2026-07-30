from ekip.ingestion.pdf_loader import PDFLoaderService
from ekip.metadata.metadata_service import MetadataService
from ekip.registry.document_registry import DocumentRegistry
from ekip.logger.logging import logger

class DocumentIngestionPipeline :
    """
    Enterprise document ingestion pipeline.
    """
    def __init__(self):
        self.loader = PDFLoaderService()
        self.metadata_service = MetadataService()

        self.registry = DocumentRegistry()
    
   
    def run(self):
        """
        Execute the document ingestion pipeline.
        """

        logger.info("=" * 60)
        logger.info("Starting Document Ingestion Pipeline")
        logger.info("=" * 60)

        # -------------------------------------------------
        # Step 1 : Load PDFs
        # -------------------------------------------------

        documents = self.loader.load_directory("data/raw")

        logger.info(f"Loaded {len(documents)} document(s).")
        
        # -------------------------------------------------
        # Step 2 : Enrich Metadata
        # -------------------------------------------------

        processed_documents = []

        for document in documents:

            # -----------------------------------------
            # Attach Enterprise Metadata
            # -----------------------------------------

            enriched_document = self.metadata_service.attach_metadata(document)

            # -----------------------------------------
            # Register Document
            # -----------------------------------------

            self.registry.register_document(enriched_document.metadata)

            processed_documents.append(enriched_document)

        logger.info(f"Processed {len(processed_documents)} document(s).")
        logger.info("=" * 60)
        logger.info("Document Ingestion Pipeline Completed Successfully")
        logger.info("=" * 60)


        return processed_documents