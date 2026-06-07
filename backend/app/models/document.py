import uuid
from typing import Optional, Any

from sqlalchemy import String, Integer, ForeignKey, Enum, JSON
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base


class Document(Base):
    """
    Document model representing an uploaded file and its metadata.
    """
    __tablename__ = "documents"

    # Core attributes
    filename: Mapped[str] = mapped_column(String(255), nullable=False)
    original_path: Mapped[str] = mapped_column(String(1024), nullable=False) # S3/MinIO path
    file_hash: Mapped[str] = mapped_column(String(255), index=True, nullable=False)
    file_size_bytes: Mapped[int] = mapped_column(Integer, nullable=False)
    mime_type: Mapped[str] = mapped_column(String(100), nullable=False)
    
    # Relationships
    collection_id: Mapped[Optional[uuid.UUID]] = mapped_column(
        UUID(as_uuid=True), ForeignKey("collections.id", ondelete="SET NULL"), index=True
    )
    collection = relationship("Collection", back_populates="documents")
    
    chunks = relationship("Chunk", back_populates="document", cascade="all, delete-orphan")
    
    # Extracted metadata (parties, dates, governing law, etc.)
    metadata_: Mapped[dict[str, Any]] = mapped_column("metadata", JSONB, default=dict)
    
    # Document Structure Tree (DST)
    structure_tree: Mapped[Optional[dict[str, Any]]] = mapped_column(JSONB)
    
    # Status
    status: Mapped[str] = mapped_column(String(50), default="uploaded", index=True) # uploaded, parsing, chunking, embedding, completed, failed
    error_message: Mapped[Optional[str]] = mapped_column(String(1024))
    
    # Soft delete
    is_deleted: Mapped[bool] = mapped_column(default=False)

    def __repr__(self) -> str:
        return f"<Document {self.filename} (Status: {self.status})>"
