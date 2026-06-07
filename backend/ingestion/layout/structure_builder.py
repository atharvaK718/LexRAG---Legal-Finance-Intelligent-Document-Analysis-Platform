from typing import Optional

from .models.document_elements import DocumentElement, HeadingElement, DocumentNode
from config.logging_config import get_logger

logger = get_logger(__name__)

class StructureBuilder:
    """
    Builds a Document Structure Tree (DST) from a flat list of document elements.
    Maintains parent-child relationships based on heading levels.
    """
    
    def build(self, elements: list[DocumentElement]) -> DocumentNode:
        """Construct the DST."""
        logger.info(f"Building Document Structure Tree from {len(elements)} elements")
        
        root = DocumentNode(
            node_id="root",
            title="Document Root",
            level=0
        )
        
        # Stack to keep track of the current active node at each heading level
        # Index 0 is root (level 0), index 1 is level 1, etc.
        stack: list[DocumentNode] = [root]
        
        for i, el in enumerate(elements):
            if isinstance(el, HeadingElement):
                level = el.level
                
                # Create new node for this heading
                node_title = el.text if el.text else f"Section {el.numbering}"
                if el.numbering and el.numbering not in (el.text or ""):
                    node_title = f"{el.numbering} {node_title}"
                    
                new_node = DocumentNode(
                    node_id=f"node_{el.element_id}",
                    title=node_title,
                    level=level,
                )
                
                # Find appropriate parent
                # Pop from stack until we find a parent with level < current level
                while len(stack) > 1 and stack[-1].level >= level:
                    stack.pop()
                    
                parent = stack[-1]
                new_node.parent_id = parent.node_id
                parent.children.append(new_node)
                
                # Push new node to stack
                stack.append(new_node)
                
            else:
                # Content element (text, table, etc.) belongs to the current active node
                current_node = stack[-1]
                current_node.content_elements.append(el)
                
        return root
        
    def to_dict(self, node: DocumentNode) -> dict:
        """Convert tree to dictionary for JSON serialization."""
        return {
            "node_id": node.node_id,
            "title": node.title,
            "level": node.level,
            "content_count": len(node.content_elements),
            "children": [self.to_dict(child) for child in node.children]
        }
