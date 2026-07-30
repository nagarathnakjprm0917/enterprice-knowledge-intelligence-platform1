from ekip.ingestion.pdf_loader import (
    PDFLoaderService,
)


def main():

    loader = PDFLoaderService()

    documents = loader.load_directory(
        "data/raw"
    )

    for index, document in enumerate(
        documents,
        start=1,
    ):

        print()
        print("=" * 80)

        print(
            f"DOCUMENT {index}"
        )

        print("=" * 80)

        print(
            "Content:"
        )

        print(
            document.page_content[:200]
        )

        print()

        print(
            "Metadata:"
        )

        print(
            document.metadata
        )


if __name__ == "__main__":

    main()
