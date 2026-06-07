from abc import ABC, abstractmethod
from typing import Any

from ingestion.layout.models.document_elements import DocumentNode


class BaseChunker(ABC):
    """
    Abstract base class for chunking strategies.
    Takes a Document Structure Tree and yields manageable chunks of text with metadata.
    """
    
    def __init__(self, min_size: int = 100, max_size: int = 2000, overlap: int = 200):
        self.min_size = min_size
        self.max_size = max_size
        self.overlap = overlap

    @abstractmethod
    def chunk(self, root_node: DocumentNode, document_id: str) -> list[dict[str, Any]]:
        """
        Convert a document structure tree into a list of chunk dictionaries.
        
        Args:
            root_node: The root node of the Document Structure Tree.
            document_id: UUID string of the parent document.
            
        Returns:
            List of dictionaries representing chunks ready for database insertion.
        """
        pass
