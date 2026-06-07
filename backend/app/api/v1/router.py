from fastapi import APIRouter

from .endpoints import query, documents

api_router = APIRouter()
api_router.include_router(query.router, prefix="/query", tags=["query"])
api_router.include_router(documents.router, prefix="/documents", tags=["documents"])
