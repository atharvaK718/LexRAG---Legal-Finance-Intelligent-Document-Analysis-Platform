import re
from typing import Any

from .base_chunker import BaseChunker
from ingestion.layout.models.document_elements import DocumentNode
from config.logging_config import get_logger

logger = get_logger(__name__)


class LegalChunker(BaseChunker):
    """
    Domain-specific chunker for Legal documents.
    Specifically handles Definition sections, Recitals, and specific clause types.
    """

    def chunk(self, root_node: DocumentNode, document_id: str) -> list[dict[str, Any]]:
        logger.info(f"Legal chunking for document {document_id}")
        chunks: list[dict[str, Any]] = []
        
        # Flatten tree into nodes to process sequentially
        nodes: list[tuple[DocumentNode, str]] = []
        self._flatten_tree(root_node, [], nodes)
        
        for node, section_path in nodes:
            text = node.get_full_text().strip()
            if not text:
                continue
                
            chunk_type = "text"
            metadata: dict[str, Any] = {"node_id": node.node_id}
            
            # 1. Detect Definitions
            # If the section path implies definitions (e.g., "Article 1 > Definitions")
            if "definition" in section_path.lower():
                # Try to extract defined term
                match = re.match(r"^[\"'](.*?)[\"']\s+(?:means|shall mean|has the meaning)", text, re.IGNORECASE)
                if match:
                    chunk_type = "definition"
                    metadata["defined_term"] = match.group(1)
            
            # 2. Detect Recitals
            elif "recital" in section_path.lower() or text.lower().startswith("whereas"):
                chunk_type = "recital"
                
            # Create chunk
            # If it's too big, we just store it (legal chunks prefer completeness over size limits)
            # but we'll flag it
            if len(text) > self.max_size * 2:
                logger.warning(f"Large legal chunk detected in {section_path}")
                
            chunks.append({
                "text": text,
                "document_id": document_id,
                "strategy": "legal",
                "section_path": section_path,
                "chunk_type": chunk_type,
                "metadata": metadata
            })
            
        for i, chunk in enumerate(chunks):
            chunk["chunk_index"] = i
            
        return chunks

    def _flatten_tree(self, node: DocumentNode, current_path: list[str], result: list[tuple[DocumentNode, str]]) -> None:
        path_name = node.title if node.title else f"Node {node.node_id}"
        if node.level > 0:
            current_path = current_path + [path_name]
            
        section_path_str = " > ".join(current_path) if current_path else "Root"
        
        # Only add leaf nodes or nodes with direct content
        if node.content_elements:
            # We create a pseudo-node with just this node's content, no children, for the text extraction
            local_node = DocumentNode(node_id=node.node_id, title=node.title, level=node.level, content_elements=node.content_elements)
            result.append((local_node, section_path_str))
            
        for child in node.children:
            self._flatten_tree(child, current_path, result)
