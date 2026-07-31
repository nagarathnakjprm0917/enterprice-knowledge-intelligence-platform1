from fastapi import FastAPI

from ekip.api.routes.query import router
from ekip.api.routes.auth import router as auth_router
from ekip.api.exceptions import general_exception_handler


app = FastAPI(
    title="Enterprise Knowledge Intelligence Platform",
    description="Enterprise RAG-based Knowledge Assistant",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)


app.add_exception_handler(
    Exception,
    general_exception_handler,
)


app.include_router(router)
app.include_router(auth_router)


@app.get("/health",tags=["Health"],)
def health_check():

    return {
        "status": "healthy",
        "service": "EKIP",
        "version": "1.0.0",
    }