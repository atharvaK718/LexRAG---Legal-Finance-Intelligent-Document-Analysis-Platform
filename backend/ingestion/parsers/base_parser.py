from abc import ABC, abstractmethod
from typing import Any, BinaryIO, Optional
from pathlib import Path


class BaseParser(ABC):
    """
    Abstract base class for all document parsers.
    Defines the standard interface for extracting raw content from various file formats.
    """
    
    @abstractmethod
    async def parse(self, file_stream: BinaryIO, filename: str, **kwargs: Any) -> dict[str, Any]:
        """
        Parse the given file stream and extract its contents.
        
        Args:
            file_stream: Binary stream of the file to parse.
            filename: Original name of the file.
            **kwargs: Additional parsing options.
            
        Returns:
            A dictionary containing parsed elements (text blocks, tables, images, metadata).
            
        Raises:
            DocumentProcessingError: If parsing fails.
        """
        pass
    
    @abstractmethod
    def supported_mime_types(self) -> list[str]:
        """Return a list of MIME types supported by this parser."""
        pass
