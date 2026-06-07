import uuid
from typing import Optional, Any

from sqlalchemy import String, ForeignKey, Float, Text, Integer
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base


class QueryLog(Base):
    """
    Log of RAG queries, generation traces, and metadata for evaluation/monitoring.
    """
    __tablename__ = "query_logs"

    # Context
    user_id: Mapped[Optional[uuid.UUID]] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="SET NULL"), index=True
    )
    user = relationship("User", back_populates="query_logs")
    trace_id: Mapped[Optional[str]] = mapped_column(String(255), index=True) # General trace ID
    
    # Request
    query_text: Mapped[str] = mapped_column(Text, nullable=False)
    query_type: Mapped[Optional[str]] = mapped_column(String(50))
    
    # Response
    response_text: Mapped[Optional[str]] = mapped_column(Text)
    
    # Retrieval
    documents_searched: Mapped[int] = mapped_column(Integer, default=0)
    chunks_retrieved: Mapped[int] = mapped_column(Integer, default=0)
    chunks_used: Mapped[int] = mapped_column(Integer, default=0)
    retrieved_chunk_ids: Mapped[list[str]] = mapped_column(JSONB, default=list) # List of Qdrant point IDs
    
    # Verification
    confidence_score: Mapped[Optional[float]] = mapped_column(Float)
    confidence_level: Mapped[Optional[str]] = mapped_column(String(20))
    verification_metrics: Mapped[dict[str, Any]] = mapped_column(JSONB, default=dict)
    
    # Performance
    processing_time_ms: Mapped[int] = mapped_column(Integer, default=0)
    llm_tokens_used: Mapped[int] = mapped_column(Integer, default=0)

    # Feedback relationship
    feedback = relationship("Feedback", back_populates="query_log", uselist=False, cascade="all, delete-orphan")

    def __repr__(self) -> str:
        return f"<QueryLog {self.id} type={self.query_type}>"
