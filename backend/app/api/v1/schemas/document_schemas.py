from typing import Any, Optional
from datetime import datetime
from pydantic import BaseModel

class DocumentBase(BaseModel):
    filename: str
    collection_id: Optional[str] = None
    metadata: dict[str, Any] = {}

class DocumentCreate(DocumentBase):
    pass

class DocumentResponse(DocumentBase):
    id: str
    status: str
    file_size_bytes: int
    created_at: datetime
    
    class Config:
        from_attributes = True

class DocumentUploadResponse(BaseModel):
    document_id: str
    job_id: str
    status: str
