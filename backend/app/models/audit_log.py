import uuid
from typing import Optional, Any

from sqlalchemy import String, ForeignKey, Integer
from sqlalchemy.dialects.postgresql import UUID, JSONB, INET
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base


class AuditLog(Base):
    """
    Immutable audit log for tracking user actions and system events.
    Crucial for Legal & Finance environments.
    """
    __tablename__ = "audit_logs"

    # User context
    user_id: Mapped[Optional[uuid.UUID]] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="SET NULL"), index=True
    )
    user = relationship("User", back_populates="audit_logs")
    
    # Request context
    ip_address: Mapped[Optional[str]] = mapped_column(String(50))
    user_agent: Mapped[Optional[str]] = mapped_column(String(512))
    
    # Action details
    action: Mapped[str] = mapped_column(String(100), index=True, nullable=False) # e.g., "document_upload", "query"
    resource_type: Mapped[str] = mapped_column(String(50), index=True, nullable=False) # e.g., "document", "collection"
    resource_id: Mapped[Optional[str]] = mapped_column(String(255), index=True)
    
    # Outcome
    status: Mapped[str] = mapped_column(String(20), nullable=False) # "success", "failure"
    details: Mapped[dict[str, Any]] = mapped_column(JSONB, default=dict)
    
    def __repr__(self) -> str:
        return f"<AuditLog {self.action} on {self.resource_type}:{self.resource_id} ({self.status})>"
