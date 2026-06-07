from typing import Any
import re

class DateExtractor:
    """
    Extracts dates and deadlines from text.
    """
    
    def extract(self, text: str) -> list[str]:
        dates = []
        
        # Very basic date pattern: Month DD, YYYY
        pattern = r"([A-Z][a-z]+ \d{1,2}, \d{4})"
        for match in re.finditer(pattern, text):
            dates.append(match.group(1))
            
        # Basic relative deadline pattern: "within X days"
        rel_pattern = r"(within \d+ (?:days|months|years) (?:after|of))"
        for match in re.finditer(rel_pattern, text):
            dates.append(match.group(1))
            
        return list(set(dates))
