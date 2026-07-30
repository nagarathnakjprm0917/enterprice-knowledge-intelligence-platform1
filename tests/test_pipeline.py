from ekip.pipelines.document_ingestion_pipeline import DocumentIngestionPipeline


pipeline = DocumentIngestionPipeline()

documents = pipeline.run()

print("\nProcessed Documents:")

for doc in documents:

    print("-" * 40)

    print(doc.metadata["document_name"])

    print(doc.metadata["department"])

    print(doc.metadata["document_type"])