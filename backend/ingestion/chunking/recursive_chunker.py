from typing import Any, Optional

from .base_chunker import BaseChunker
from ingestion.layout.models.document_elements import DocumentNode
from config.logging_config import get_logger

logger = get_logger(__name__)

class RecursiveChunker(BaseChunker):
    """
    Standard recursive character text splitter.
    Used as a fallback when document structure is poorly defined.
    """

    def __init__(self, min_size: int = 100, max_size: int = 1000, overlap: int = 200, separators: Optional[list[str]] = None):
        super().__init__(min_size, max_size, overlap)
        self.separators = separators or ["\n\n", "\n", ". ", " ", ""]

    def chunk(self, root_node: DocumentNode, document_id: str) -> list[dict[str, Any]]:
        logger.info(f"Recursive chunking for document {document_id}")
        text = root_node.get_full_text()
        raw_chunks = self._split_text(text, self.separators)
        
        chunks = []
        for i, c in enumerate(raw_chunks):
            chunks.append({
                "text": c,
                "document_id": document_id,
                "strategy": "recursive",
                "chunk_type": "text",
                "chunk_index": i,
                "metadata": {}
            })
        return chunks
        
    def _split_text(self, text: str, separators: list[str]) -> list[str]:
        """Recursively split text based on list of separators."""
        final_chunks = []
        
        separator = separators[-1]
        for s in separators:
            if s == "":
                separator = s
                break
            if s in text:
                separator = s
                break
                
        splits = text.split(separator) if separator else list(text)
        
        current_chunk = []
        current_length = 0
        
        for s in splits:
            s_len = len(s) + len(separator) if separator else len(s)
            
            if current_length + s_len > self.max_size and current_chunk:
                # Need to finalize current chunk
                joined = separator.join(current_chunk) if separator else "".join(current_chunk)
                if len(joined) > self.max_size and len(separators) > 1:
                    # Even joined is too big, recurse
                    final_chunks.extend(self._split_text(joined, separators[1:]))
                else:
                    final_chunks.append(joined)
                    
                # Setup next chunk with overlap
                current_chunk = []
                current_length = 0
                
            current_chunk.append(s)
            current_length += s_len
            
        if current_chunk:
            joined = separator.join(current_chunk) if separator else "".join(current_chunk)
            final_chunks.append(joined)
            
        return final_chunks
