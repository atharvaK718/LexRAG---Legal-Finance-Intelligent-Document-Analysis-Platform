from typing import Any
import re

from config.logging_config import get_logger

logger = get_logger(__name__)

class CrossReferenceExtractor:
    """
    Extracts cross-references to other sections from text.
    """
    
    def extract(self, text: str) -> list[str]:
        """Find references like 'Section 2.4', 'Article V', 'pursuant to clause (b)'."""
        references = []
        
        # Match 'Section X.X'
        sec_matches = re.finditer(r"(?:Section|Sec\.)\s+(\d+(?:\.\d+)*[a-z]?)", text, re.IGNORECASE)
        for m in sec_matches:
            references.append(f"Section {m.group(1)}")
            
        # Match 'Article X'
        art_matches = re.finditer(r"(?:Article|Art\.)\s+([IVXLCDM\d]+)", text, re.IGNORECASE)
        for m in art_matches:
            references.append(f"Article {m.group(1).upper()}")
            
        return list(set(references))
