from typing import Any
from pydantic import BaseModel

class GenericResponse(BaseModel):
    message: str
    status: str = "success"

class ErrorResponse(BaseModel):
    error: str
    details: dict[str, Any] = {}
