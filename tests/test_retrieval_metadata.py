from ekip.pipelines.retrieval_pipeline import (
    RetrievalPipeline,
)


def main():

    retriever = RetrievalPipeline()

    documents = retriever.run(
        "How many casual leaves do employees get?"
    )

    print()

    print(
        f"Retrieved documents: "
        f"{len(documents)}"
    )

    for index, document in enumerate(
        documents,
        start=1,
    ):

        print()
        print("=" * 80)

        print(
            f"RESULT {index}"
        )

        print("=" * 80)

        print(
            document.page_content[:300]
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