import uuid
from typing import Optional

from sqlalchemy import String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base


class Collection(Base):
    """
    Collection/Matter model to group related documents.
    In Legal contexts, this often represents a 'Matter' or 'Deal'.
    """
    __tablename__ = "collections"

    name: Mapped[str] = mapped_column(String(255), index=True, nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text)
    
    # Relationships
    documents = relationship("Document", back_populates="collection", cascade="all, delete-orphan")

    def __repr__(self) -> str:
        return f"<Collection {self.name}>"
