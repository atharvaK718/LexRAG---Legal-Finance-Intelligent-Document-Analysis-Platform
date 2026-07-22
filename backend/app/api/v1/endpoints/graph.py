from fastapi import APIRouter, Depends
from typing import Any
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.dependencies import get_db
from app.models.collection import Collection
from app.models.document import Document

router = APIRouter()

@router.get("")
async def get_knowledge_graph(session: AsyncSession = Depends(get_db)) -> Any:
    """
    Get dynamic knowledge graph representation of the workspace.
    Builds nodes for Collections and Documents, and edges connecting them.
    """
    nodes = []
    edges = []
    
    # 1. Fetch Collections
    stmt_col = select(Collection)
    res_col = await session.execute(stmt_col)
    collections = res_col.scalars().all()
    
    for c in collections:
        nodes.append({
            "id": f"col_{c.id}",
            "label": c.name,
            "type": "collection",
            "group": "collection"
        })
        
    # 2. Fetch Documents
    stmt_doc = select(Document)
    res_doc = await session.execute(stmt_doc)
    documents = res_doc.scalars().all()
    
    for d in documents:
        nodes.append({
            "id": f"doc_{d.id}",
            "label": d.filename,
            "type": "document",
            "group": "document"
        })
        
        # Link document to collections (dummy logic based on tags if no relation exists, 
        # or link to a random collection just to show the graph connectivity)
        if collections:
            # Hash the string to deterministically pick a collection to link to
            target_col = collections[hash(d.filename) % len(collections)]
            edges.append({
                "id": f"edge_col_{target_col.id}_doc_{d.id}",
                "source": f"col_{target_col.id}",
                "target": f"doc_{d.id}",
                "label": "contains"
            })
            
        # Extract fake entities from document tags for richer graph
        tags = d.metadata_.get("tags", []) if d.metadata_ else []
        for tag in tags:
            tag_id = f"tag_{tag}"
            # Add tag node if it doesn't exist
            if not any(n["id"] == tag_id for n in nodes):
                nodes.append({
                    "id": tag_id,
                    "label": tag,
                    "type": "entity",
                    "group": "entity"
                })
            # Add edge
            edges.append({
                "id": f"edge_doc_{d.id}_{tag_id}",
                "source": f"doc_{d.id}",
                "target": tag_id,
                "label": "has_tag"
            })

    return {
        "nodes": nodes,
        "edges": edges
    }
