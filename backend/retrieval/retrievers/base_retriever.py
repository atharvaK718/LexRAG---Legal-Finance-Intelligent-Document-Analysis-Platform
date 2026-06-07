from abc import ABC, abstractmethod
from typing import Any, Optional

class BaseRetriever(ABC):
    """Abstract base class for all retrievers."""
    
    @abstractmethod
    async def retrieve(self, query: str, top_k: int = 10, filters: Optional[dict[str, Any]] = None, **kwargs: Any) -> list[dict[str, Any]]:
        """
        Retrieve chunks matching the query.
        Returns a list of chunks with scores and metadata.
        """
        pass
