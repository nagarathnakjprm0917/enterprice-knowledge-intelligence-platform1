from ekip.ingestion.pdf_loader import PDFLoaderService
from ekip.config.settings import settings

loader = PDFLoaderService()

documents = loader.load_directory(settings.RAW_DATA_DIR)

print(f"Documents Loaded : {len(documents)}")

if documents:
    print("\nFirst Page:\n")
    print(documents[0].page_content[:500])

    print("\nMetadata:\n")
    print(documents[0].metadata)