from fastapi import APIRouter, Depends
from typing import Any
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.dependencies import get_db
from app.models.query_log import QueryLog

router = APIRouter()

@router.get("")
async def get_history(session: AsyncSession = Depends(get_db)) -> Any:
    """
    Get query history.
    """
    stmt = select(QueryLog).order_by(QueryLog.created_at.desc())
    result = await session.execute(stmt)
    logs = result.scalars().all()
    
    return [
        {
            "id": str(log.id),
            "query": log.query_text,
            "date": log.created_at.strftime("%Y-%m-%d %H:%M:%S") if log.created_at else "Unknown",
            "tokens": f"{log.llm_tokens_used or 0}",
            "docs": 0 # We could count retrieved sources here
        }
        for log in logs
    ]
