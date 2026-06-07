from typing import Any
import re

from config.logging_config import get_logger

logger = get_logger(__name__)

class DefinitionExtractor:
    """
    Extracts defined terms from a legal document text.
    """
    
    def extract(self, text: str) -> dict[str, str]:
        """
        Extract defined terms and their definitions.
        Returns a dict mapping term to definition.
        """
        logger.info("Extracting defined terms")
        definitions: dict[str, str] = {}
        
        # Pattern: "Term" means XYZ.
        pattern1 = re.compile(r"[\"“]([A-Z][a-zA-Z\s]+)[\"”]\s+(?:means|shall mean)\s+(.*?)(?:\.|\;)", re.DOTALL)
        
        # Pattern: ... (the "Term")
        pattern2 = re.compile(r"(.*?)\s+\([\"\“]([A-Z][a-zA-Z\s]+)[\"\”]\)", re.DOTALL)
        
        for match in pattern1.finditer(text):
            term = match.group(1).strip()
            definition = match.group(2).strip().replace('\n', ' ')
            if len(term) < 50: # Sanity check
                definitions[term] = definition
                
        # For inline definitions, the preceding text is often the entity name
        for match in pattern2.finditer(text):
            term = match.group(2).strip()
            # Grab last 100 chars as context for the definition
            context = match.group(1)[-100:].strip().replace('\n', ' ')
            if len(term) < 50 and term not in definitions:
                definitions[term] = f"Inline definition context: ...{context}"
                
        return definitions
