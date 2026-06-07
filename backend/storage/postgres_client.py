from typing import Any, Optional
import uuid
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.models.document import Document
from app.models.chunk import Chunk
from config.logging_config import get_logger

logger = get_logger(__name__)

class PostgresClient:
    """Wrapper for common Postgres operations related to documents and chunks."""
    
    def __init__(self, session: AsyncSession):
        self.session = session
        
    async def create_document(self, doc_data: dict[str, Any]) -> Document:
        """Create a new document record."""
        doc = Document(**doc_data)
        self.session.add(doc)
        await self.session.commit()
        await self.session.refresh(doc)
        return doc
        
    async def update_document_status(self, document_id: str, status: str, error_message: Optional[str] = None) -> None:
        """Update document processing status."""
        stmt = select(Document).where(Document.id == uuid.UUID(document_id))
        result = await self.session.execute(stmt)
        doc = result.scalar_one_or_none()
        
        if doc:
            doc.status = status
            if error_message:
                doc.error_message = error_message
            await self.session.commit()
            
    async def save_chunks(self, chunks_data: list[dict[str, Any]]) -> None:
        """Bulk save chunk metadata to Postgres."""
        chunks = [Chunk(**data) for data in chunks_data]
        self.session.add_all(chunks)
        await self.session.commit()
