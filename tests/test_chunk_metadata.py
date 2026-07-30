from ekip.ingestion.pdf_loader import (
    PDFLoaderService,
)

from ekip.chunking.text_chunker import (
    TextChunker,
)


def main():

    loader = PDFLoaderService()

    documents = loader.load_directory(
        "data/raw"
    )

    chunker = TextChunker()

    chunks = chunker.chunk_documents(
        documents
    )

    print()

    print(
        f"Total chunks: {len(chunks)}"
    )

    for index, chunk in enumerate(
        chunks[:5],
        start=1,
    ):

        print()
        print("=" * 80)

        print(
            f"CHUNK {index}"
        )

        print("=" * 80)

        print(
            chunk.page_content[:200]
        )

        print()

        print(
            "Metadata:"
        )

        print(
            chunk.metadata
        )


if __name__ == "__main__":

    main()