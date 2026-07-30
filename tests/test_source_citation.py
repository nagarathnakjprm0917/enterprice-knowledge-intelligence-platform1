from ekip.rag.source_citation import (
    SourceCitationService,
)

from langchain_core.documents import Document


def main():

    documents = [

        Document(
            page_content=(
                "Employees are entitled "
                "to 12 casual leaves."
            ),
            metadata={
                "file_name": "leave_policy.pdf",
                "page_number": 1,
            },
        ),

        Document(
            page_content=(
                "Leave requests require "
                "manager approval."
            ),
            metadata={
                "file_name": "leave_policy.pdf",
                "page_number": 1,
            },
        ),

        Document(
            page_content=(
                "Travel reimbursement "
                "details..."
            ),
            metadata={
                "file_name": "travel_policy.pdf",
                "page_number": 2,
            },
        ),
    ]

    citation_service = (
        SourceCitationService()
    )

    sources = (
        citation_service.extract_sources(
            documents
        )
    )

    print()

    print(
        "Extracted Sources:"
    )

    print()

    for source in sources:

        print(
            f"File: "
            f"{source['file_name']}"
        )

        print(
            f"Page: "
            f"{source['page_number']}"
        )

        print()


if __name__ == "__main__":

    main()