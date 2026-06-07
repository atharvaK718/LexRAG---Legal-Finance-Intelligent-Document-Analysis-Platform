from typing import Any

from .base_chunker import BaseChunker
from ingestion.layout.models.document_elements import DocumentNode
from config.logging_config import get_logger

logger = get_logger(__name__)

class TableChunker(BaseChunker):
    """
    Chunker specifically designed to handle tables without breaking their structure.
    """

    def chunk(self, root_node: DocumentNode, document_id: str) -> list[dict[str, Any]]:
        logger.info(f"Table chunking for document {document_id}")
        chunks: list[dict[str, Any]] = []
        
        # We only look for table elements
        self._find_tables(root_node, document_id, chunks, [])
        
        for i, chunk in enumerate(chunks):
            chunk["chunk_index"] = i
            
        return chunks

    def _find_tables(self, node: DocumentNode, document_id: str, chunks: list[dict[str, Any]], current_path: list[str]) -> None:
        path_name = node.title if node.title else f"Node {node.node_id}"
        if node.level > 0:
            current_path = current_path + [path_name]
            
        section_path_str = " > ".join(current_path) if current_path else "Root"
        
        for el in node.content_elements:
            if el.element_type == "table":
                md_table = el.to_markdown() # type: ignore
                # If table is extremely large, we might need to split by rows, keeping header
                # For this implementation, we keep it intact
                chunks.append({
                    "text": md_table,
                    "document_id": document_id,
                    "strategy": "table",
                    "section_path": section_path_str,
                    "chunk_type": "table",
                    "metadata": {"node_id": node.node_id}
                })
                
        for child in node.children:
            self._find_tables(child, document_id, chunks, current_path)
