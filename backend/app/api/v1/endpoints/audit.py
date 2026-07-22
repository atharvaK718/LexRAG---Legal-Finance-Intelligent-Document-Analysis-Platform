from fastapi import APIRouter, Depends
from typing import Any
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.dependencies import get_db
from app.models.audit_log import AuditLog

router = APIRouter()

@router.get("")
async def get_audit_logs(session: AsyncSession = Depends(get_db)) -> Any:
    """
    Get system audit logs.
    """
    stmt = select(AuditLog).order_by(AuditLog.created_at.desc())
    result = await session.execute(stmt)
    logs = result.scalars().all()
    
    return [
        {
            "id": str(log.id),
            "event": log.action,
            "user": str(log.user_id) if log.user_id else "system_api",
            "ip": log.ip_address or "unknown",
            "date": log.created_at.strftime("%Y-%m-%d %H:%M:%S") if log.created_at else "Unknown",
            "status": log.status
        }
        for log in logs
    ]
