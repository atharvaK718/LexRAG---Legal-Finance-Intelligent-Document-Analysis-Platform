from fastapi import APIRouter, File, UploadFile, Form, Depends, HTTPException, status
from typing import Any, Optional
import uuid
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.document import Document

from app.api.v1.schemas.document_schemas import DocumentUploadResponse
from app.dependencies import get_db
from storage.postgres_client import PostgresClient
from storage.local_storage_client import LocalStorageClient
from ingestion.pipeline import IngestionPipeline
from config.logging_config import get_logger

logger = get_logger(__name__)

router = APIRouter()
pipeline = IngestionPipeline()
local_storage = LocalStorageClient()

@router.post("/upload", response_model=DocumentUploadResponse)
async def upload_document(
    file: UploadFile = File(...),
    collection_id: Optional[str] = Form(None),
    session: AsyncSession = Depends(get_db)
) -> Any:
    """
    Upload a document for processing.
    """
    if not file.filename:
        raise HTTPException(status_code=400, detail="No filename provided")
        
    logger.info(f"Received document upload: {file.filename}")
    
    document_id = str(uuid.uuid4())
    job_id = str(uuid.uuid4())
    
    # 1. Save to local storage
    file_path = await local_storage.upload_file(file.file, f"{document_id}_{file.filename}")
    if not file_path:
        raise HTTPException(status_code=500, detail="Failed to save file to local storage")
        
    # 2. Create Postgres record
    pg_client = PostgresClient(session)
    doc_data = {
        "id": uuid.UUID(document_id),
        "filename": file.filename,
        "collection_id": uuid.UUID(collection_id) if collection_id else None,
        "status": "processing"
    }
    await pg_client.create_document(doc_data)
    
    # 3. Synchronously run ingestion pipeline (as requested)
    # Re-open file stream since local_storage consumed it
    file_stream = await local_storage.get_file_stream(f"{document_id}_{file.filename}")
    if file_stream:
        # We don't await this if it's supposed to run in background, but the prompt says:
        # "a synchronous call to ingestion/pipeline.py is fine for now."
        # We should await it.
        result = await pipeline.process_document(file_stream, file.filename, document_id)
        if result["status"] == "success":
            await pg_client.update_document_status(document_id, "completed")
        else:
            await pg_client.update_document_status(document_id, "failed", result.get("error"))
        file_stream.close()
    
    return DocumentUploadResponse(
        document_id=document_id,
        job_id=job_id,
        status="completed" if file_stream and result["status"] == "success" else "processing"
    )

@router.get("")
async def get_documents(session: AsyncSession = Depends(get_db)) -> Any:
    """
    Get all documents.
    """
    stmt = select(Document).order_by(Document.created_at.desc())
    result = await session.execute(stmt)
    docs = result.scalars().all()
    
    return [
        {
            "id": str(doc.id),
            "name": doc.filename,
            "type": doc.mime_type.split('/')[-1].upper() if doc.mime_type else 'UNKNOWN',
            "size": f"{doc.file_size_bytes / 1024 / 1024:.2f} MB" if doc.file_size_bytes else '0 MB',
            "uploaded": doc.created_at.strftime("%Y-%m-%d") if doc.created_at else "Unknown",
            "status": doc.status.capitalize(),
            "tags": doc.metadata_.get("tags", []) if doc.metadata_ else []
        }
        for doc in docs
    ]
