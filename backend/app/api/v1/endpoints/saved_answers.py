from fastapi import APIRouter, Depends
from typing import Any
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.dependencies import get_db
from app.models.saved_answer import SavedAnswer

router = APIRouter()

@router.get("")
async def get_saved_answers(session: AsyncSession = Depends(get_db)) -> Any:
    """
    Get all saved answers.
    """
    stmt = select(SavedAnswer).order_by(SavedAnswer.created_at.desc())
    result = await session.execute(stmt)
    answers = result.scalars().all()
    
    return [
        {
            "id": str(a.id),
            "title": a.title,
            "question": a.question,
            "answer": a.answer,
            "created_at": a.created_at.isoformat() if a.created_at else None
        }
        for a in answers
    ]
