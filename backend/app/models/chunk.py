import uuid
from typing import Optional, Any

from sqlalchemy import String, Integer, ForeignKey, Text
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base


class Chunk(Base):
    """
    Text chunk extracted from a document.
    Maintains relationships to parent document and section hierarchy.
    Embeddings are stored in Qdrant, not here.
    """
    __tablename__ = "chunks"

    # Core content
    text: Mapped[str] = mapped_column(Text, nullable=False)
    chunk_index: Mapped[int] = mapped_column(Integer, nullable=False) # Order within document
    
    # Relationships
    document_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("documents.id", ondelete="CASCADE"), index=True, nullable=False
    )
    document = relationship("Document", back_populates="chunks")
    
    # Chunking strategy used
    strategy: Mapped[str] = mapped_column(String(50), nullable=False)
    
    # Source pointers
    page_number: Mapped[Optional[int]] = mapped_column(Integer)
    section_path: Mapped[Optional[str]] = mapped_column(String(1024)) # e.g., "Article 1 > Section 1.1"
    
    # Chunk classification
    chunk_type: Mapped[str] = mapped_column(String(50), default="text", index=True) # text, table, definition, heading
    
    # Enrichment
    metadata_: Mapped[dict[str, Any]] = mapped_column("metadata", JSONB, default=dict)
    summary: Mapped[Optional[str]] = mapped_column(Text)

    def __repr__(self) -> str:
        return f"<Chunk {self.chunk_index} from Doc {self.document_id}>"
