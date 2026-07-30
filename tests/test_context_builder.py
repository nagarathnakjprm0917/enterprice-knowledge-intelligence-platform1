from langchain_core.documents import Document

from ekip.rag.context_builder import ContextBuilder


documents = [

    Document(
        page_content=(
            "Employees are entitled to "
            "12 casual leaves per year."
        ),
        metadata={
            "document_name": "leave_policy.pdf",
            "department": "HR",
        },
    ),

    Document(
        page_content=(
            "Leave requests must be approved "
            "by the reporting manager."
        ),
        metadata={
            "document_name": "leave_policy.pdf",
            "department": "HR",
        },
    ),
]


builder = ContextBuilder()

context = builder.build_context(
    documents
)

print("=" * 80)

print("GENERATED CONTEXT")

print("=" * 80)

print(context)