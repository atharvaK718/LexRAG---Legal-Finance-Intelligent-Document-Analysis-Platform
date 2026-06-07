from typing import Any

from .base_chunker import BaseChunker
from ingestion.layout.models.document_elements import DocumentNode
from config.logging_config import get_logger

logger = get_logger(__name__)


class StructureChunker(BaseChunker):
    """
    Primary chunking strategy.
    Respects document structure boundaries (sections, clauses).
    If a section is too large, it recursively splits it, but tries to keep structural integrity.
    """

    def chunk(self, root_node: DocumentNode, document_id: str) -> list[dict[str, Any]]:
        logger.info(f"Structure chunking for document {document_id}")
        chunks: list[dict[str, Any]] = []
        self._traverse_and_chunk(root_node, document_id, chunks, [])
        
        # Ensure sequential indices
        for i, chunk in enumerate(chunks):
            chunk["chunk_index"] = i
            
        return chunks

    def _traverse_and_chunk(self, node: DocumentNode, document_id: str, chunks: list[dict[str, Any]], current_path: list[str]) -> None:
        """Recursively traverse DST and create chunks."""
        path_name = node.title if node.title else f"Node {node.node_id}"
        if node.level > 0: # Skip root in path
            current_path = current_path + [path_name]
            
        section_path_str = " > ".join(current_path) if current_path else "Root"
        
        # Assemble text for this specific node (not its children)
        node_texts = []
        has_table = False
        for el in node.content_elements:
            if el.element_type == "table":
                has_table = True
                node_texts.append(el.to_markdown()) # type: ignore
            elif el.text:
                node_texts.append(el.text)
                
        combined_text = "\n\n".join(node_texts)
        
        if combined_text.strip():
            # If text fits in max_size, it's one chunk
            if len(combined_text) <= self.max_size:
                chunks.append({
                    "text": combined_text,
                    "document_id": document_id,
                    "strategy": "structure",
                    "section_path": section_path_str,
                    "chunk_type": "table" if has_table else "text",
                    "metadata": {"node_id": node.node_id}
                })
            else:
                # Need to split. Fallback to basic overlap chunking for this large block
                self._split_large_text(combined_text, document_id, section_path_str, node.node_id, chunks, has_table)
                
        # Recurse into children
        for child in node.children:
            self._traverse_and_chunk(child, document_id, chunks, current_path)

    def _split_large_text(self, text: str, document_id: str, section_path: str, node_id: str, chunks: list[dict[str, Any]], is_table: bool) -> None:
        """Split a large block of text using overlap."""
        words = text.split(" ")
        current_chunk_words: list[str] = []
        current_length = 0
        
        for word in words:
            word_len = len(word) + 1 # +1 for space
            if current_length + word_len > self.max_size and len(current_chunk_words) > 0:
                # Save current chunk
                chunks.append({
                    "text": " ".join(current_chunk_words),
                    "document_id": document_id,
                    "strategy": "structure_split",
                    "section_path": section_path,
                    "chunk_type": "table" if is_table else "text",
                    "metadata": {"node_id": node_id, "split": True}
                })
                # Keep overlap words
                overlap_words = []
                overlap_len = 0
                for w in reversed(current_chunk_words):
                    if overlap_len + len(w) > self.overlap:
                        break
                    overlap_words.insert(0, w)
                    overlap_len += len(w) + 1
                    
                current_chunk_words = overlap_words
                current_length = overlap_len
                
            current_chunk_words.append(word)
            current_length += word_len
            
        if current_chunk_words:
            chunks.append({
                "text": " ".join(current_chunk_words),
                "document_id": document_id,
                "strategy": "structure_split",
                "section_path": section_path,
                "chunk_type": "table" if is_table else "text",
                "metadata": {"node_id": node_id, "split": True}
            })
