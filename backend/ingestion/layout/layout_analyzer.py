import re
from typing import Any

from .models.document_elements import DocumentElement, HeadingElement, TextElement, TableElement
from config.logging_config import get_logger

logger = get_logger(__name__)

class LayoutAnalyzer:
    """
    Analyzes raw parsed blocks and classifies them into structured elements.
    Detects headings, paragraphs, lists, etc., using heuristics.
    """
    
    # Regex patterns for legal document numbering
    ARTICLE_PATTERN = re.compile(r"^(?:ARTICLE|Article)\s+([IVXLCDM\d]+)[.:\s]*(.*)")
    SECTION_PATTERN = re.compile(r"^(?:SECTION|Section)\s+(\d+(?:\.\d+)*)[.:\s]*(.*)")
    CLAUSE_PATTERN = re.compile(r"^(\d+(?:\.\d+)+)[.:\s]+(.*)")
    LETTER_LIST_PATTERN = re.compile(r"^\(([a-z])\)\s+(.*)")
    ROMAN_LIST_PATTERN = re.compile(r"^\(([ivx]+)\)\s+(.*)")
    
    def analyze(self, parsed_data: dict[str, Any]) -> list[DocumentElement]:
        """Convert raw parsed blocks into typed DocumentElements."""
        logger.info("Analyzing document layout and classifying elements")
        
        elements: list[DocumentElement] = []
        raw_blocks = parsed_data.get("text_blocks", [])
        
        for block in raw_blocks:
            b_type = block.get("type", "text")
            text = block.get("text", "")
            b_id = block.get("id", "unknown")
            page_num = block.get("page_number")
            
            if not text and b_type != "table":
                continue
                
            if b_type == "table":
                # Tables are already classified by parser usually
                elements.append(TableElement(
                    element_id=b_id,
                    data=block.get("data", []),
                    page_number=page_num
                ))
                continue
                
            if b_type == "heading":
                # Pre-classified heading (e.g., from DOCX/HTML)
                level = block.get("level", 1)
                elements.append(HeadingElement(
                    element_id=b_id,
                    text=text,
                    level=level,
                    page_number=page_num
                ))
                continue
            
            # Heuristic-based classification for raw text
            is_heading, h_level, numbering, clean_text = self._detect_heading(text)
            
            if is_heading:
                elements.append(HeadingElement(
                    element_id=b_id,
                    text=clean_text,
                    level=h_level,
                    numbering=numbering,
                    page_number=page_num,
                    metadata={"original_text": text}
                ))
            else:
                elements.append(TextElement(
                    element_id=b_id,
                    text=text,
                    page_number=page_num
                ))
                
        return elements
        
    def _detect_heading(self, text: str) -> tuple[bool, int, str | None, str]:
        """
        Detect if a text block is a heading based on legal patterns.
        Returns (is_heading, level, numbering, clean_text).
        """
        text = text.strip()
        
        # 1. Article (Level 1)
        m = self.ARTICLE_PATTERN.match(text)
        if m:
            return True, 1, f"Article {m.group(1)}", m.group(2) if m.group(2) else text
            
        # 2. Section (Level 2)
        m = self.SECTION_PATTERN.match(text)
        if m:
            return True, 2, f"Section {m.group(1)}", m.group(2) if m.group(2) else text
            
        # 3. Clause (Level 3+) e.g., 1.1.2
        m = self.CLAUSE_PATTERN.match(text)
        if m:
            number = m.group(1)
            level = len(number.split(".")) + 1
            return True, min(level, 6), number, m.group(2)
            
        # 4. ALL CAPS SHORT LINE (Often a heading if not too long)
        if text.isupper() and len(text) < 100 and len(text.split()) < 15:
            return True, 2, None, text
            
        return False, 0, None, text
