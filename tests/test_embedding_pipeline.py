from ekip.ingestion.pdf_loader import PDFLoaderService
from ekip.metadata.metadata_service import MetadataService
from ekip.pipelines.embedding_pipeline import EmbeddingPipeline

loader = PDFLoaderService()
metadata_service = MetadataService()

documents = loader.load_directory("data/raw")

processed_documents = []

for document in documents:
    processed_documents.append(
        metadata_service.attach_metadata(document)
    )

pipeline = EmbeddingPipeline()

vector_store = pipeline.run(processed_documents)

print("\nEmbedding Pipeline completed successfully!")