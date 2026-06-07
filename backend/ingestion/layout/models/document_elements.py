from typing import Any, Optional
from pydantic import BaseModel, Field


class DocumentElement(BaseModel):
    """Base element parsed from a document."""
    element_id: str
    element_type: str = Field(..., description="text, heading, list_item, table, image")
    text: Optional[str] = None
    page_number: Optional[int] = None
    metadata: dict[str, Any] = Field(default_factory=dict)


class TextElement(DocumentElement):
    """Standard text paragraph."""
    element_type: str = "text"


class HeadingElement(DocumentElement):
    """Section heading."""
    element_type: str = "heading"
    level: int = Field(default=1, description="Heading level 1-6")
    numbering: Optional[str] = Field(None, description="e.g., '1.1(a)'")


class TableElement(DocumentElement):
    """Extracted table."""
    element_type: str = "table"
    data: list[list[str]] = Field(default_factory=list, description="2D array of table cells")
    
    def to_markdown(self) -> str:
        """Convert table data to markdown string."""
        if not self.data:
            return ""
        
        md = ""
        # Assuming first row is header
        headers = self.data[0]
        md += "| " + " | ".join(headers) + " |\n"
        md += "| " + " | ".join(["---"] * len(headers)) + " |\n"
        
        for row in self.data[1:]:
            # Pad row if shorter than headers
            padded_row = row + [""] * (len(headers) - len(row))
            md += "| " + " | ".join(padded_row[:len(headers)]) + " |\n"
            
        return md


class DocumentNode(BaseModel):
    """A node in the Document Structure Tree (DST)."""
    node_id: str
    title: Optional[str] = None
    content_elements: list[DocumentElement] = Field(default_factory=list)
    children: list['DocumentNode'] = Field(default_factory=list)
    level: int = 0
    parent_id: Optional[str] = None
    
    def get_full_text(self) -> str:
        """Get text of this node and all children."""
        texts = []
        if self.title:
            texts.append(self.title)
        
        for el in self.content_elements:
            if el.element_type == "table":
                texts.append(el.to_markdown()) # type: ignore
            elif el.text:
                texts.append(el.text)
                
        for child in self.children:
            texts.append(child.get_full_text())
            
        return "\n\n".join(texts)
