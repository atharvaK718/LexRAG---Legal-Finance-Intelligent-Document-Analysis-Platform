import pytest
import io
from ingestion.parsers.pdf_parser import PDFParser

@pytest.mark.asyncio
async def test_pdf_parser_initialization():
    parser = PDFParser()
    assert "application/pdf" in parser.supported_mime_types()

@pytest.mark.asyncio
async def test_pdf_parser_empty_stream():
    parser = PDFParser()
    empty_stream = io.BytesIO(b"")
    
    with pytest.raises(Exception): # Assuming it fails on invalid PDF bytes
        await parser.parse(empty_stream, "test.pdf")
