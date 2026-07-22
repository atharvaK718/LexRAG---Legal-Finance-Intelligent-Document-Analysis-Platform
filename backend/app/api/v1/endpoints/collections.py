from fastapi import APIRouter, Depends
from typing import Any
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.dependencies import get_db
from app.models.collection import Collection

router = APIRouter()

@router.get("")
async def get_collections(session: AsyncSession = Depends(get_db)) -> Any:
    """
    Get all collections.
    """
    stmt = select(Collection).order_by(Collection.created_at.desc())
    result = await session.execute(stmt)
    collections = result.scalars().all()
    
    return [
        {
            "id": str(c.id),
            "name": c.name,
            "docs": 0, # We can aggregate this later
            "updated": c.updated_at.strftime("%Y-%m-%d") if c.updated_at else "Unknown",
            "color": "bg-primary",
            "isStarred": False
        }
        for c in collections
    ]
