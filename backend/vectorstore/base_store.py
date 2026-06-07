from abc import ABC, abstractmethod
from typing import Any, Optional


class BaseVectorStore(ABC):
    """Abstract base class for vector store implementations."""

    @abstractmethod
    async def create_collection(self, collection_name: str, dimension: int, **kwargs) -> bool:
        pass

    @abstractmethod
    async def upsert(self, collection_name: str, points: list[dict[str, Any]]) -> bool:
        """
        Upsert points. 
        Points should have 'id', 'vector' (or vectors dict), and 'payload'.
        """
        pass

    @abstractmethod
    async def search(
        self, 
        collection_name: str, 
        query_vector: list[float], 
        limit: int = 10,
        filters: Optional[dict[str, Any]] = None,
        vector_name: Optional[str] = None
    ) -> list[dict[str, Any]]:
        pass
        
    @abstractmethod
    async def delete_by_document(self, collection_name: str, document_id: str) -> bool:
        pass
