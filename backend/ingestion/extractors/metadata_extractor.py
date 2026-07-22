from typing import Any
import re

from config.logging_config import get_logger
from ingestion.extractors.party_extractor import PartyExtractor
from ingestion.extractors.date_extractor import DateExtractor
from ingestion.extractors.cross_reference_extractor import CrossReferenceExtractor
from ingestion.extractors.definition_extractor import DefinitionExtractor

logger = get_logger(__name__)

class MetadataExtractor:
    """
    Extracts document-level metadata using regex and simple heuristics.
    In a full implementation, this would use LLM calls for complex extraction.
    """
    
    def extract(self, text: str, filename: str) -> dict[str, Any]:
        """Extract metadata from the first few pages of text."""
        logger.info(f"Extracting metadata for {filename}")
        
        # Use first 5000 chars for metadata extraction
        header_text = text[:5000]
        
        metadata: dict[str, Any] = {
            "document_type": "unknown",
            "governing_law": None,
            "effective_date": None,
            "parties": []
        }
        
        # 1. Document Type Heuristics
        lower_header = header_text.lower()
        if "master service agreement" in lower_header or " msa " in lower_header:
            metadata["document_type"] = "master_service_agreement"
        elif "non-disclosure agreement" in lower_header or " nda " in lower_header:
            metadata["document_type"] = "nda"
        elif "employment agreement" in lower_header:
            metadata["document_type"] = "employment_agreement"
        elif "form 10-k" in lower_header:
            metadata["document_type"] = "sec_10k"
            
        # 2. Governing Law
        law_match = re.search(r"governed by(?: and construed in accordance with)? the laws of the (State|Commonwealth) of ([A-Z][a-z]+(?:\s+[A-Z][a-z]+)?)", header_text, re.IGNORECASE)
        if law_match:
            metadata["governing_law"] = law_match.group(2).strip()
            
        # 3. Simple Date Extraction (very basic regex)
        date_match = re.search(r"dated as of ([A-Z][a-z]+ \d{1,2}, \d{4})", header_text, re.IGNORECASE)
        if date_match:
            metadata["effective_date"] = date_match.group(1)
            
        # 4. Use Sub-Extractors
        party_extractor = PartyExtractor()
        date_extractor = DateExtractor()
        cross_ref_extractor = CrossReferenceExtractor()
        def_extractor = DefinitionExtractor()
        
        metadata["parties"].extend(party_extractor.extract(header_text))
        metadata["dates"] = date_extractor.extract(text)
        metadata["cross_references"] = cross_ref_extractor.extract(text)
        metadata["definitions"] = def_extractor.extract(text)
            
        return metadata
