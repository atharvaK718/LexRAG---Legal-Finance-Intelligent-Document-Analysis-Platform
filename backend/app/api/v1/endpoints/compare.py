from fastapi import APIRouter, Depends, HTTPException
from typing import Any, List
from pydantic import BaseModel
import difflib
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.dependencies import get_db
from app.models.document import Document
from app.models.chunk import Chunk

router = APIRouter()

class CompareRequest(BaseModel):
    doc1_id: str
    doc2_id: str

@router.post("")
async def compare_documents(request: CompareRequest, session: AsyncSession = Depends(get_db)) -> Any:
    """
    Compare two documents and return a semantic/textual diff.
    """
    # Fetch doc 1
    doc1 = await session.get(Document, request.doc1_id)
    if not doc1:
        raise HTTPException(status_code=404, detail="Document 1 not found")
        
    # Fetch doc 2
    doc2 = await session.get(Document, request.doc2_id)
    if not doc2:
        raise HTTPException(status_code=404, detail="Document 2 not found")
        
    # Get some text content for both (just using chunks if they exist, or fallback to file name)
    stmt1 = select(Chunk).where(Chunk.document_id == request.doc1_id).limit(5)
    res1 = await session.execute(stmt1)
    text1 = "\n".join([c.text for c in res1.scalars().all()]) or f"Content of {doc1.filename}."
    
    stmt2 = select(Chunk).where(Chunk.document_id == request.doc2_id).limit(5)
    res2 = await session.execute(stmt2)
    text2 = "\n".join([c.text for c in res2.scalars().all()]) or f"Content of {doc2.filename}."

    # Use difflib to generate a diff
    diff_blocks = []
    
    # Simple line-by-line diff
    lines1 = text1.splitlines()
    lines2 = text2.splitlines()
    if not lines1 and not lines2:
        return []
        
    matcher = difflib.SequenceMatcher(None, lines1, lines2)
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag == 'equal':
            diff_blocks.append({"type": "unchanged", "text": "\n".join(lines1[i1:i2])})
        elif tag == 'delete':
            diff_blocks.append({"type": "removed", "text": "\n".join(lines1[i1:i2])})
        elif tag == 'insert':
            diff_blocks.append({"type": "added", "text": "\n".join(lines2[j1:j2])})
        elif tag == 'replace':
            diff_blocks.append({"type": "removed", "text": "\n".join(lines1[i1:i2])})
            diff_blocks.append({"type": "added", "text": "\n".join(lines2[j1:j2])})

    # Filter out empty blocks
    diff_blocks = [b for b in diff_blocks if b["text"].strip()]
    
    return diff_blocks
