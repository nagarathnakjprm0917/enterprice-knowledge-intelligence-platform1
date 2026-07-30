from ekip.registry.document_registry import DocumentRegistry

registry = DocumentRegistry()

documents = registry.get_documents()

print(f"Total Documents: {len(documents)}")

for document in documents:
    print(document["document_name"])