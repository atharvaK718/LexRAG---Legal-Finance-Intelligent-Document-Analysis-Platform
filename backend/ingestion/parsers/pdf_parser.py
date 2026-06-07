from typing import Any, BinaryIO
import io
import fitz  # PyMuPDF

from .base_parser import BaseParser
from app.core.exceptions import DocumentProcessingError
from config.logging_config import get_logger

logger = get_logger(__name__)


class PDFParser(BaseParser):
    """
    Parser for PDF documents using PyMuPDF (fitz) for native extraction.
    In a full production implementation, this would also integrate OCR (e.g., Azure Document Intelligence)
    for scanned pages or images within the PDF.
    """
    
    def supported_mime_types(self) -> list[str]:
        return ["application/pdf"]

    async def parse(self, file_stream: BinaryIO, filename: str, **kwargs: Any) -> dict[str, Any]:
        """Parse a PDF file into text blocks and metadata."""
        logger.info(f"Parsing PDF document: {filename}")
        
        try:
            # Read file stream into memory
            file_bytes = file_stream.read()
            doc = fitz.open(stream=file_bytes, filetype="pdf")
            
            parsed_data: dict[str, Any] = {
                "metadata": {
                    "filename": filename,
                    "page_count": len(doc),
                    "author": doc.metadata.get("author", ""),
                    "title": doc.metadata.get("title", ""),
                    "creation_date": doc.metadata.get("creationDate", ""),
                },
                "pages": [],
                "text_blocks": []
            }
            
            for page_num, page in enumerate(doc):
                # Extract text blocks with layout information
                # flags=fitz.TEXT_PRESERVE_LIGATURES | fitz.TEXT_PRESERVE_WHITESPACE
                blocks = page.get_text("dict")["blocks"]
                
                page_data = {
                    "page_number": page_num + 1,
                    "width": page.rect.width,
                    "height": page.rect.height,
                    "blocks": []
                }
                
                for b_idx, block in enumerate(blocks):
                    # Text block
                    if block.get("type") == 0:
                        text = ""
                        for line in block.get("lines", []):
                            for span in line.get("spans", []):
                                text += span.get("text", "")
                            text += "\n"
                        
                        text = text.strip()
                        if text:
                            block_data = {
                                "id": f"p{page_num+1}_b{b_idx}",
                                "type": "text",
                                "bbox": block.get("bbox"),
                                "text": text,
                                "page_number": page_num + 1
                            }
                            page_data["blocks"].append(block_data)
                            parsed_data["text_blocks"].append(block_data)
                            
                    # Image block (simplified)
                    elif block.get("type") == 1:
                         block_data = {
                                "id": f"p{page_num+1}_img{b_idx}",
                                "type": "image",
                                "bbox": block.get("bbox"),
                                "page_number": page_num + 1
                         }
                         page_data["blocks"].append(block_data)
                         parsed_data["text_blocks"].append(block_data)
                         
                parsed_data["pages"].append(page_data)
                
            doc.close()
            return parsed_data
            
        except Exception as e:
            logger.error(f"Failed to parse PDF {filename}: {str(e)}", exc_info=True)
            raise DocumentProcessingError(f"PDF parsing failed: {str(e)}")
