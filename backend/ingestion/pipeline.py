from typing import Any, BinaryIO
import io
from pathlib import Path
import uuid

from app.models.document import Document
from ingestion.parsers.pdf_parser import PDFParser
from ingestion.parsers.docx_parser import DocxParser
from ingestion.parsers.html_parser import HTMLParser
from ingestion.layout.layout_analyzer import LayoutAnalyzer
from ingestion.layout.structure_builder import StructureBuilder
from ingestion.chunking.structure_chunker import StructureChunker
from ingestion.chunking.legal_chunker import LegalChunker
from ingestion.chunking.chunk_enricher import ChunkEnricher
from ingestion.extractors.metadata_extractor import MetadataExtractor
from ingestion.layout.table_extractor import TableExtractor
from ingestion.chunking.table_chunker import TableChunker
from config.logging_config import get_logger

logger = get_logger(__name__)


class IngestionPipeline:
    """
    Orchestrates the entire document ingestion process.
    """
    
    def __init__(self):
        self.pdf_parser = PDFParser()
        self.docx_parser = DocxParser()
        self.html_parser = HTMLParser()
        self.layout_analyzer = LayoutAnalyzer()
        self.structure_builder = StructureBuilder()
        self.structure_chunker = StructureChunker()
        self.legal_chunker = LegalChunker()
        self.table_extractor = TableExtractor()
        self.table_chunker = TableChunker()
        self.chunk_enricher = ChunkEnricher()
        self.metadata_extractor = MetadataExtractor()

    async def process_document(self, file_stream: BinaryIO, filename: str, document_id: str) -> dict[str, Any]:
        """
        Run the full ingestion pipeline for a document.
        """
        logger.info(f"Starting ingestion pipeline for {filename} ({document_id})")
        
        try:
            # 1. Parse based on file extension
            ext = Path(filename).suffix.lower()
            if ext == ".pdf":
                parsed_data = await self.pdf_parser.parse(file_stream, filename)
            elif ext in [".docx", ".doc"]:
                parsed_data = await self.docx_parser.parse(file_stream, filename)
            elif ext in [".html", ".htm"]:
                parsed_data = await self.html_parser.parse(file_stream, filename)
            else:
                raise ValueError(f"Unsupported file extension: {ext}")
                
            # 2. Layout Analysis
            elements = self.layout_analyzer.analyze(parsed_data)
            
            # Explicitly extract tables and try to integrate them if they existed
            table_data = self.table_extractor.extract_from_pdf(filename)
            
            # 3. Structure Building (DST)
            root_node = self.structure_builder.build(elements)
            
            # 4. Extract global metadata
            full_text = root_node.get_full_text()
            metadata = self.metadata_extractor.extract(full_text, filename)
            
            # 5. Chunking
            # Choose chunker based on document type. Default to legal for LexRAG.
            doc_type = metadata.get("document_type", "unknown")
            if doc_type in ["contract", "master_service_agreement", "nda"]:
                chunks = self.legal_chunker.chunk(root_node, document_id)
            else:
                chunks = self.structure_chunker.chunk(root_node, document_id)
                
            # Run table chunker independently to capture tables intact
            table_chunks = self.table_chunker.chunk(root_node, document_id)
            chunks.extend(table_chunks)
                
            # 6. Enrichment
            enriched_chunks = []
            for chunk in chunks:
                enriched_chunks.append(self.chunk_enricher.enrich(chunk))
                
            # Note: In a full pipeline, embeddings would be generated here and stored
            # in Qdrant, Neo4j, and Postgres. This is handled by orchestration layer.
            
            logger.info(f"Ingestion complete for {filename}: generated {len(enriched_chunks)} chunks.")
            
            return {
                "status": "success",
                "document_id": document_id,
                "metadata": metadata,
                "chunk_count": len(enriched_chunks),
                "structure_tree": self.structure_builder.to_dict(root_node),
                "chunks": enriched_chunks
            }
            
        except Exception as e:
            logger.error(f"Pipeline failed for {filename}: {str(e)}", exc_info=True)
            return {
                "status": "failure",
                "document_id": document_id,
                "error": str(e)
            }
