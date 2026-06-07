from typing import Any

from config.logging_config import get_logger

logger = get_logger(__name__)


class TableExtractor:
    """
    Advanced table extraction logic.
    In a full production environment, this would wrap something like 
    Camelot, Tabula, or Azure Document Intelligence's prebuilt-layout model.
    """
    
    def extract_from_pdf(self, file_path: str) -> list[dict[str, Any]]:
        """
        Extract tables from a PDF using advanced layout models.
        Placeholder for integration with Azure Document Intelligence or Camelot.
        """
        logger.info(f"Extracting tables from {file_path}")
        # In production:
        # return call_azure_doc_intel_for_tables(file_path)
        return []

    def process_table_for_llm(self, table_data: list[list[str]]) -> str:
        """
        Convert a 2D array table into a format optimized for LLM understanding (Markdown).
        Handles financial tables specific nuances if needed.
        """
        if not table_data:
            return ""
            
        md = ""
        # 1. Ensure all rows have same number of columns
        max_cols = max(len(row) for row in table_data)
        normalized_table = []
        for row in table_data:
            normalized_table.append(row + [""] * (max_cols - len(row)))
            
        # 2. Extract headers
        headers = [h.replace("\n", " ").strip() for h in normalized_table[0]]
        
        md += "| " + " | ".join(headers) + " |\n"
        md += "| " + " | ".join(["---"] * len(headers)) + " |\n"
        
        # 3. Add data rows
        for row in normalized_table[1:]:
            clean_row = [cell.replace("\n", " ").replace("|", "\\|").strip() for cell in row]
            md += "| " + " | ".join(clean_row) + " |\n"
            
        return md
