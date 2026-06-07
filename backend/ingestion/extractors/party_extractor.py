from typing import Any
import re

class PartyExtractor:
    """
    Extracts party names and their roles from contract preambles.
    """
    
    def extract(self, text: str) -> list[dict[str, str]]:
        parties = []
        
        # Try to find block: "... between [Party A] (... 'Role A') and [Party B] (... 'Role B')"
        # This is a highly simplified regex for demonstration
        pattern = r"between\s+(.*?)\s+\(.*?(?:\"|“)(.*?)(?:\"|”)\).*?and\s+(.*?)\s+\(.*?(?:\"|“)(.*?)(?:\"|”)\)"
        
        match = re.search(pattern, text, re.IGNORECASE | re.DOTALL)
        if match:
            parties.append({"name": match.group(1).strip(), "role": match.group(2).strip()})
            parties.append({"name": match.group(3).strip(), "role": match.group(4).strip()})
            
        return parties
