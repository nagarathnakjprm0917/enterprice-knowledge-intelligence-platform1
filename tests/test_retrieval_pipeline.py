from ekip.pipelines.retrieval_pipeline import RetrievalPipeline

pipeline = RetrievalPipeline()

documents = pipeline.run(
    "How many casual leaves are employees entitled to?"
)

print("\n")

for i, doc in enumerate(documents, start=1):

    print("=" * 80)

    print(f"Document {i}")

    print()

    print(doc.page_content)

    print()

    print(doc.metadata)