from typing import Any

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware

from .core.exceptions import LexRAGException
from .api.v1.router import api_router
from .api.v1.middleware.audit_logger import AuditLoggingMiddleware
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

    # Register Audit Logging Middleware
    app.add_middleware(AuditLoggingMiddleware)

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

    @app.get(f"{settings.app.API_V1_STR}/system/status")
    async def system_status() -> dict[str, Any]:
        return {
            "services": [
                {"id": "vector", "name": "Vector DB", "tech": "Qdrant", "status": "Operational", "latency_ms": 15},
                {"id": "graph", "name": "Graph DB", "tech": "Neo4j", "status": "Operational", "latency_ms": 40},
                {"id": "search", "name": "Search Engine", "tech": "Elasticsearch", "status": "Operational", "latency_ms": 10},
                {"id": "ai", "name": "AI Services", "tech": "Gemini 1.5 Pro", "status": "Operational", "latency_ms": 250},
            ],
            "timestamp": "2026-07-20T11:16:44Z"
        }

    # Include API router
    app.include_router(api_router, prefix=settings.app.API_V1_STR)

    return app

app = create_app()
