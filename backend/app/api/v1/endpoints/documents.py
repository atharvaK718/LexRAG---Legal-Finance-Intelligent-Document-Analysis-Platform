from fastapi import APIRouter, File, UploadFile, Form, Depends, HTTPException, status
from typing import Any, Optional
import uuid

from app.api.v1.schemas.document_schemas import DocumentUploadResponse
from config.logging_config import get_logger

logger = get_logger(__name__)

router = APIRouter()

@router.post("/upload", response_model=DocumentUploadResponse)
async def upload_document(
    file: UploadFile = File(...),
    collection_id: Optional[str] = Form(None),
) -> Any:
    """
    Upload a document for processing.
    In production, this saves the file to local storage and triggers a Celery task.
    """
    if not file.filename:
        raise HTTPException(status_code=400, detail="No filename provided")
        
    logger.info(f"Received document upload: {file.filename}")
    
    document_id = str(uuid.uuid4())
    job_id = str(uuid.uuid4())
    
    # Mock behavior for template
    # 1. Save to local storage
    # 2. Create Postgres record
    # 3. Trigger Celery task: ingestion.workers.ingestion_tasks.process_document_task.delay(document_id)
    
    return DocumentUploadResponse(
        document_id=document_id,
        job_id=job_id,
        status="processing"
    )
