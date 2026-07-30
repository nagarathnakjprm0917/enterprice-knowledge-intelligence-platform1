from typing import List

from pydantic import BaseModel, Field


class ChatMessage(BaseModel):

    role: str

    content: str


class QueryRequest(BaseModel):

    question: str = Field(
        ...,
        min_length=3,
        description=(
            "Question to ask the "
            "enterprise knowledge assistant."
        ),
    )

    history: List[ChatMessage] = []


class SourceCitation(BaseModel):

    file_name: str

    page_number: int


class QueryResponse(BaseModel):

    question: str

    answer: str

    sources: List[SourceCitation] = []