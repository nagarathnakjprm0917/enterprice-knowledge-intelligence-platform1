from ekip.ingestion.pdf_loader import PDFLoaderService
from ekip.chunking.text_chunker import TextChunker

loader = PDFLoaderService()
chunker = TextChunker()

documents = loader.load_directory("data/raw")

chunks = chunker.chunk_documents(documents)

print(f"Documents : {len(documents)}")
print(f"Chunks    : {len(chunks)}")

print("\nFirst Chunk\n")
print(chunks[0].page_content[:500])

print("\nMetadata\n")
print(chunks[0].metadata)