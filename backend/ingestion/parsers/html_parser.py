from typing import Any, BinaryIO
from bs4 import BeautifulSoup

from .base_parser import BaseParser
from app.core.exceptions import DocumentProcessingError
from config.logging_config import get_logger

logger = get_logger(__name__)


class HTMLParser(BaseParser):
    """
    Parser for HTML documents (like SEC filings) using BeautifulSoup.
    """
    
    def supported_mime_types(self) -> list[str]:
        return ["text/html"]

    async def parse(self, file_stream: BinaryIO, filename: str, **kwargs: Any) -> dict[str, Any]:
        """Parse an HTML file."""
        logger.info(f"Parsing HTML document: {filename}")
        
        try:
            content = file_stream.read().decode("utf-8", errors="ignore")
            soup = BeautifulSoup(content, "html.parser")
            
            parsed_data: dict[str, Any] = {
                "metadata": {
                    "filename": filename,
                    "title": soup.title.string if soup.title else "",
                },
                "text_blocks": [],
                "tables": []
            }
            
            # Simplified extraction: grab headings, paragraphs, and tables
            block_id = 0
            
            for element in soup.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'p', 'table']):
                text = element.get_text(separator=" ", strip=True)
                if not text:
                    continue
                    
                if element.name.startswith('h'):
                    block_data = {
                        "id": f"html_{block_id}",
                        "type": "heading",
                        "level": int(element.name[1]),
                        "text": text,
                        "page_number": None
                    }
                    parsed_data["text_blocks"].append(block_data)
                    
                elif element.name == 'p':
                    block_data = {
                        "id": f"html_{block_id}",
                        "type": "text",
                        "text": text,
                        "page_number": None
                    }
                    parsed_data["text_blocks"].append(block_data)
                    
                elif element.name == 'table':
                    table_data = []
                    for row in element.find_all('tr'):
                        row_data = [cell.get_text(strip=True) for cell in row.find_all(['td', 'th'])]
                        if any(row_data): # Avoid empty rows
                            table_data.append(row_data)
                    
                    if table_data:
                        block_data = {
                            "id": f"html_{block_id}",
                            "type": "table",
                            "data": table_data,
                            "page_number": None
                        }
                        parsed_data["tables"].append(block_data)
                        parsed_data["text_blocks"].append(block_data) # Treat as text block for flow
                        
                block_id += 1
                
            return parsed_data
            
        except Exception as e:
            logger.error(f"Failed to parse HTML {filename}: {str(e)}", exc_info=True)
            raise DocumentProcessingError(f"HTML parsing failed: {str(e)}")
