import time
import uuid
from typing import Callable, Any

from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware

from config.logging_config import get_logger

logger = get_logger(__name__)

class AuditLoggingMiddleware(BaseHTTPMiddleware):
    """
    Middleware to log all requests and responses for auditing purposes.
    Essential for Legal & Finance applications.
    """
    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        request_id = str(uuid.uuid4())
        start_time = time.time()
        
        # Log Request (careful not to consume body stream if not needed, 
        # but for true audit logging, body is often captured elsewhere or cloned)
        logger.info(
            f"API Request Started: {request.method} {request.url.path}",
            extra={
                "request_id": request_id,
                "method": request.method,
                "path": request.url.path,
                "client_ip": request.client.host if request.client else None
            }
        )
        
        response = None
        try:
            response = await call_next(request)
        except Exception as e:
            logger.error(f"API Request Failed: {str(e)}", exc_info=True, extra={"request_id": request_id})
            raise
        finally:
            process_time_ms = int((time.time() - start_time) * 1000)
            status_code = response.status_code if response else 500
            
            logger.info(
                f"API Request Completed: {request.method} {request.url.path} - {status_code} ({process_time_ms}ms)",
                extra={
                    "request_id": request_id,
                    "status_code": status_code,
                    "process_time_ms": process_time_ms
                }
            )
            
            # In Phase 4, we would also asynchronously write this to the Postgres audit_logs table
            
        return response
