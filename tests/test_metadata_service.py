from ekip.ingestion.pdf_loader import PDFLoaderService
from ekip.metadata.metadata_service import MetadataService

loader = PDFLoaderService()
metadata_service = MetadataService()

documents = loader.load_directory("data/raw")

documents = metadata_service.enrich_documents(documents)

print(documents[0].metadata)