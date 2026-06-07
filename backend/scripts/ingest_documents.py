"""
LexRAG Batch Document Ingestion Script
=======================================
Usage (from the lexrag/ directory, with venv activated):
    python scripts/ingest_documents.py
    python scripts/ingest_documents.py --docs-dir "../Legal_and_Finance_Documents"
"""

import asyncio
import argparse
import sys
import uuid
from pathlib import Path

# Make sure lexrag package root is on the path
LEXRAG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(LEXRAG_ROOT))

from config.logging_config import get_logger
from config.settings import settings
from ingestion.pipeline import IngestionPipeline
from embeddings.embedding_manager import EmbeddingManager
from vectorstore.qdrant_store import QdrantStore

logger = get_logger("ingest_documents")

DEFAULT_DOCS_DIR = Path(__file__).resolve().parent.parent.parent / "Legal_and_Finance_Documents"


async def ingest_one(filepath, pipeline, embedder, store, collection):
    document_id = str(uuid.uuid4())
    logger.info(f"[{filepath.name}] document_id={document_id}")

    with open(filepath, "rb") as f:
        result = await pipeline.process_document(
            file_stream=f,
            filename=filepath.name,
            document_id=document_id,
        )

    if result["status"] != "success":
        logger.error(f"[{filepath.name}] FAILED: {result.get('error')}")
        return {"file": filepath.name, "status": "failed", "error": result.get("error")}

    chunks = result["chunks"]
    logger.info(f"[{filepath.name}] {len(chunks)} chunks produced")

    if not chunks:
        return {"file": filepath.name, "status": "skipped", "reason": "no chunks"}

    qdrant_points = embedder.embed_chunks(chunks)
    success = await store.upsert(collection_name=collection, points=qdrant_points)

    if success:
        return {
            "file": filepath.name,
            "status": "success",
            "document_id": document_id,
            "chunks": len(qdrant_points),
            "metadata": result["metadata"],
        }
    return {"file": filepath.name, "status": "failed", "error": "Qdrant upsert failed"}


async def main(docs_dir):
    if not docs_dir.exists():
        print(f"ERROR: Documents directory not found: {docs_dir}")
        sys.exit(1)

    pdf_files = sorted(docs_dir.glob("*.pdf"))
    if not pdf_files:
        print(f"No PDF files found in {docs_dir}")
        sys.exit(0)

    print(f"\nFound {len(pdf_files)} PDF file(s) in {docs_dir}\n")

    collection_name = settings.qdrant.QDRANT_COLLECTION_NAME
    embedding_dim   = settings.rag.EMBEDDING_DIMENSION

    pipeline = IngestionPipeline()
    embedder = EmbeddingManager()
    store    = QdrantStore()

    print(f"Ensuring Qdrant collection '{collection_name}' exists...")
    await store.create_collection(collection_name=collection_name, dimension=embedding_dim)

    results = []
    for pdf_path in pdf_files:
        result = await ingest_one(pdf_path, pipeline, embedder, store, collection_name)
        results.append(result)

    print("\n" + "=" * 62)
    print(f"  INGESTION SUMMARY  ({len(pdf_files)} documents)")
    print("=" * 62)

    for r in results:
        icon = "V" if r["status"] == "success" else ("X" if r["status"] == "failed" else "-")
        line = f"  [{icon}] {r['file']:<47}"
        if r["status"] == "success":
            line += f"  {r['chunks']} chunks | {r['metadata'].get('document_type','?')}"
        elif r["status"] == "failed":
            line += f"  ERROR: {r.get('error','unknown')}"
        print(line)

    succeeded = [r for r in results if r["status"] == "success"]
    failed    = [r for r in results if r["status"] == "failed"]
    skipped   = [r for r in results if r["status"] == "skipped"]
    print("-" * 62)
    print(f"  Succeeded: {len(succeeded)}  |  Skipped: {len(skipped)}  |  Failed: {len(failed)}")
    print("=" * 62)

    if failed:
        sys.exit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="LexRAG batch document ingestion")
    parser.add_argument("--docs-dir", type=Path, default=DEFAULT_DOCS_DIR)
    args = parser.parse_args()
    asyncio.run(main(args.docs_dir))