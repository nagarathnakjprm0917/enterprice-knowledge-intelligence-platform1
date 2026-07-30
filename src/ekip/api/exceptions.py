from fastapi import Request
from fastapi.responses import JSONResponse

from ekip.logger.logging import logger


async def general_exception_handler(request: Request,exc: Exception,):
    """
    Global exception handler for unexpected errors.
    """

    logger.exception(
        f"Unhandled exception at {request.url}"
    )

    return JSONResponse(
        status_code=500,
        content={
            "detail": "Internal server error."
        },
    )