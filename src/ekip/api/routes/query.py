from fastapi import APIRouter

from ekip.api.schemas import (
    QueryRequest,
    QueryResponse,
)

from ekip.pipelines.rag_pipeline import RAGPipeline

from ekip.logger.logging import logger


router = APIRouter(
    prefix="/api/v1",
    tags=["RAG Query"],
)


rag_pipeline = RAGPipeline()

@router.post(
    "/query",
    response_model=QueryResponse,
)
def query_knowledge_base(request: QueryRequest,):

    logger.info(
        f"Received query: {request.question}"
    )

    history = [
    message.model_dump()
    for message in request.history
    ]


    result = rag_pipeline.run(
        question=request.question,
        history=history,
    )

    return QueryResponse(
        question=request.question,
        answer=result["answer"],
        sources=result["sources"],
    )