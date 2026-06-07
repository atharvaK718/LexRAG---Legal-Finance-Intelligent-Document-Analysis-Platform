from typing import Any

from config.logging_config import get_logger
from config.settings import settings

logger = get_logger(__name__)

class ContextAssembler:
    """
    Assembles the final context string from retrieved chunks,
    optimizing for LLM consumption and token limits.
    """
    
    def assemble(self, chunks: list[dict[str, Any]], max_tokens: int = 3000) -> str:
        """
        Order chunks by structure, prepend definitions, format citations.
        """
        logger.info(f"Assembling context from {len(chunks)} chunks")
        
        if not chunks:
            return "No relevant context found."
            
        # 1. Separate definitions and regular text
        definitions = []
        regular_chunks = []
        
        for c in chunks:
            payload = c.get("payload", {})
            if payload.get("chunk_type") == "definition":
                definitions.append(payload)
            else:
                regular_chunks.append(payload)
                
        # 2. Sort regular chunks by document and section path (not by relevance score)
        # This provides the LLM with a logical reading order
        sorted_chunks = sorted(
            regular_chunks,
            key=lambda x: (x.get("document_id", ""), x.get("section_path", ""))
        )
        
        # 3. Build string
        context_parts = []
        
        # Add Definitions Header
        if definitions:
            context_parts.append("--- RELEVANT DEFINED TERMS ---")
            for d in definitions:
                term = d.get("defined_term", "Term")
                text = d.get("text", "").strip()
                context_parts.append(f"• {term}: {text}")
            context_parts.append("")
            
        # Add Document Content
        context_parts.append("--- SOURCE DOCUMENTS ---")
        current_doc = None
        
        for chunk in sorted_chunks:
            doc_id = chunk.get("document_id", "Unknown Document")
            if doc_id != current_doc:
                context_parts.append(f"\n[DOCUMENT: {doc_id}]")
                current_doc = doc_id
                
            path = chunk.get("section_path", "")
            path_str = f" ({path})" if path else ""
            
            text = chunk.get("text", "").strip()
            # Explicit citation marker for the LLM to use
            context_parts.append(f"Section{path_str}:\n{text}\n")
            
        final_context = "\n".join(context_parts)
        
        # Truncation logic based on token approximation (4 chars ~= 1 token)
        max_chars = max_tokens * 4
        if len(final_context) > max_chars:
            logger.warning(f"Context exceeds token limit, truncating. Original length: {len(final_context)}")
            final_context = final_context[:max_chars] + "\n...[Context Truncated]..."
            
        return final_context
