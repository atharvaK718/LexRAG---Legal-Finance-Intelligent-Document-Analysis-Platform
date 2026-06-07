import uuid
from typing import Optional

from sqlalchemy import String, ForeignKey, Text, Integer, Boolean
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base


class Feedback(Base):
    """
    User feedback for query responses to improve the system.
    """
    __tablename__ = "feedbacks"

    query_log_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("query_logs.id", ondelete="CASCADE"), unique=True, index=True, nullable=False
    )
    query_log = relationship("QueryLog", back_populates="feedback")
    
    user_id: Mapped[Optional[uuid.UUID]] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="SET NULL"), index=True
    )
    user = relationship("User", back_populates="feedbacks")

    # Feedback metrics
    is_helpful: Mapped[bool] = mapped_column(Boolean, nullable=False)
    accuracy_rating: Mapped[Optional[int]] = mapped_column(Integer) # 1-5 scale
    
    # Specific issues
    hallucination_reported: Mapped[bool] = mapped_column(Boolean, default=False)
    missing_information: Mapped[bool] = mapped_column(Boolean, default=False)
    bad_retrieval: Mapped[bool] = mapped_column(Boolean, default=False)
    
    comments: Mapped[Optional[str]] = mapped_column(Text)

    def __repr__(self) -> str:
        return f"<Feedback {self.id} for Query {self.query_log_id}>"
