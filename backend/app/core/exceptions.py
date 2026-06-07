from typing import Any, Optional


class LexRAGException(Exception):
    """Base exception for all LexRAG custom exceptions."""
    def __init__(self, message: str, status_code: int = 500, details: Optional[dict[str, Any]] = None):
        self.message = message
        self.status_code = status_code
        self.details = details or {}
        super().__init__(self.message)


class ConfigurationError(LexRAGException):
    """Raised when there is a configuration error."""
    def __init__(self, message: str, details: Optional[dict[str, Any]] = None):
        super().__init__(message, status_code=500, details=details)


class AuthenticationError(LexRAGException):
    """Raised when authentication fails."""
    def __init__(self, message: str = "Authentication failed", details: Optional[dict[str, Any]] = None):
        super().__init__(message, status_code=401, details=details)


class AuthorizationError(LexRAGException):
    """Raised when a user lacks permissions."""
    def __init__(self, message: str = "Not authorized to access this resource", details: Optional[dict[str, Any]] = None):
        super().__init__(message, status_code=403, details=details)


class ResourceNotFoundError(LexRAGException):
    """Raised when a requested resource is not found."""
    def __init__(self, message: str = "Resource not found", details: Optional[dict[str, Any]] = None):
        super().__init__(message, status_code=404, details=details)


class ValidationFailedError(LexRAGException):
    """Raised when data validation fails."""
    def __init__(self, message: str = "Validation failed", details: Optional[dict[str, Any]] = None):
        super().__init__(message, status_code=422, details=details)


class DocumentProcessingError(LexRAGException):
    """Raised when document ingestion/parsing fails."""
    def __init__(self, message: str = "Failed to process document", details: Optional[dict[str, Any]] = None):
        super().__init__(message, status_code=500, details=details)


class RetrievalError(LexRAGException):
    """Raised when retrieval from vector store or graph fails."""
    def __init__(self, message: str = "Failed to retrieve context", details: Optional[dict[str, Any]] = None):
        super().__init__(message, status_code=500, details=details)


class GenerationError(LexRAGException):
    """Raised when LLM generation fails."""
    def __init__(self, message: str = "Failed to generate answer", details: Optional[dict[str, Any]] = None):
        super().__init__(message, status_code=500, details=details)
