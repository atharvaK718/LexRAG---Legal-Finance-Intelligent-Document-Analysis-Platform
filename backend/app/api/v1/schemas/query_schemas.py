from typing import Any, Optional
from pydantic import BaseModel, Field

class QueryRequest(BaseModel):
    query: str = Field(..., description="The user's question or command")
    document_ids: Optional[list[str]] = Field(None, description="Specific documents to search within")
    collection_id: Optional[str] = Field(None, description="Specific collection/matter to search within")
    filters: Optional[dict[str, Any]] = Field(None, description="Additional metadata filters")
    response_format: str = Field("text", description="text, structured, comparison")

class SourceDocument(BaseModel):
    document_id: str
    section_path: Optional[str]
    text_excerpt: str
    relevance_score: float

class VerificationData(BaseModel):
    is_passed: bool
    confidence_level: str
    score: float
    flags: list[str]

class QueryResponse(BaseModel):
    answer: str
    confidence: float
    confidence_level: str
    verification: VerificationData
    sources: list[SourceDocument]
