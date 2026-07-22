from fastapi import APIRouter

from .endpoints import query, documents, collections, history, audit, saved_answers, compare, graph

api_router = APIRouter()
api_router.include_router(query.router, prefix="/query", tags=["query"])
api_router.include_router(documents.router, prefix="/documents", tags=["documents"])
api_router.include_router(collections.router, prefix="/collections", tags=["collections"])
api_router.include_router(history.router, prefix="/history", tags=["history"])
api_router.include_router(audit.router, prefix="/audit", tags=["audit"])
api_router.include_router(saved_answers.router, prefix="/saved-answers", tags=["saved-answers"])
api_router.include_router(compare.router, prefix="/compare", tags=["compare"])
api_router.include_router(graph.router, prefix="/knowledge-graph", tags=["graph"])
