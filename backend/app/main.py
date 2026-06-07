from typing import Any

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware

from .core.exceptions import LexRAGException
from .api.v1.router import api_router
from config.settings import settings


def create_app() -> FastAPI:
    """Create and configure the FastAPI application."""
    
    app = FastAPI(
        title="LexRAG API",
        description="Legal & Finance Intelligent Document Analysis Platform",
        version="0.1.0",
        openapi_url="/api/v1/openapi.json",
        docs_url="/api/v1/docs",
        redoc_url="/api/v1/redoc",
    )

    # Configure CORS
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # TODO: Restrict in production via settings
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Register global exception handler
    @app.exception_handler(LexRAGException)
    async def lexrag_exception_handler(request: Request, exc: LexRAGException) -> JSONResponse:
        return JSONResponse(
            status_code=exc.status_code,
            content={"error": exc.message, "details": exc.details},
        )
        
    @app.exception_handler(Exception)
    async def global_exception_handler(request: Request, exc: Exception) -> JSONResponse:
        # Avoid logging the actual exception to user in prod, but keeping it simple here
        return JSONResponse(
            status_code=500,
            content={"error": "An internal server error occurred."},
        )

    # Health check endpoints
    @app.get("/health")
    async def health_check() -> dict[str, Any]:
        return {"status": "ok", "version": app.version}

    # Include API router
    app.include_router(api_router, prefix=settings.app.API_V1_STR)

    return app

app = create_app()
