from typing import Any, BinaryIO
import io
import docx

from .base_parser import BaseParser
from app.core.exceptions import DocumentProcessingError
from config.logging_config import get_logger

logger = get_logger(__name__)


class DocxParser(BaseParser):
    """
    Parser for Word documents (.docx) using python-docx.
    Extracts paragraphs, headings, and tables.
    """
    
    def supported_mime_types(self) -> list[str]:
        return ["application/vnd.openxmlformats-officedocument.wordprocessingml.document"]

    async def parse(self, file_stream: BinaryIO, filename: str, **kwargs: Any) -> dict[str, Any]:
        """Parse a DOCX file."""
        logger.info(f"Parsing DOCX document: {filename}")
        
        try:
            # Load the document
            file_bytes = io.BytesIO(file_stream.read())
            doc = docx.Document(file_bytes)
            
            parsed_data: dict[str, Any] = {
                "metadata": {
                    "filename": filename,
                    "author": doc.core_properties.author,
                    "title": doc.core_properties.title,
                    "creation_date": str(doc.core_properties.created) if doc.core_properties.created else "",
                },
                "text_blocks": [],
                "tables": []
            }
            
            # Extract Paragraphs
            for i, para in enumerate(doc.paragraphs):
                text = para.text.strip()
                if not text:
                    continue
                
                # Determine basic style/type based on style name
                style_name = para.style.name.lower()
                block_type = "text"
                if "heading" in style_name:
                    block_type = "heading"
                elif "list" in style_name:
                    block_type = "list_item"
                    
                block_data = {
                    "id": f"p_{i}",
                    "type": block_type,
                    "text": text,
                    "style": para.style.name,
                    "page_number": None # DOCX doesn't have fixed pages easily
                }
                parsed_data["text_blocks"].append(block_data)
                
            # Extract Tables
            for t_idx, table in enumerate(doc.tables):
                table_data = []
                for row in table.rows:
                    row_data = [cell.text.strip() for cell in row.cells]
                    table_data.append(row_data)
                    
                block_data = {
                    "id": f"t_{t_idx}",
                    "type": "table",
                    "data": table_data,
                    "page_number": None
                }
                parsed_data["tables"].append(block_data)
                parsed_data["text_blocks"].append(block_data) # Treat table as a block for sequence
                
            return parsed_data
            
        except Exception as e:
            logger.error(f"Failed to parse DOCX {filename}: {str(e)}", exc_info=True)
            raise DocumentProcessingError(f"DOCX parsing failed: {str(e)}")
