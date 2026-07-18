
import hashlib
from models.selection import Selection

from pydantic import BaseModel
from services.llm_service import generate_answer



from fastapi import APIRouter, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import or_

from database.database import SessionLocal
from models.document import Document
from models.node import Node

router = APIRouter()


@router.get("/documents")
def get_documents():
    db: Session = SessionLocal()

    documents = db.query(Document).all()

    result = [
        {
            "id": d.id,
            "name": d.name
        }
        for d in documents
    ]

    db.close()
    return result


@router.get("/nodes/{node_id}")
def get_node(node_id: int):

    db: Session = SessionLocal()

    node = db.query(Node).filter(Node.id == node_id).first()

    if node is None:
        db.close()
        raise HTTPException(status_code=404, detail="Node not found")

    result = {
        "id": node.id,
        "heading": node.heading,
        "level": node.level,
        "body": node.body,
        "content_hash": node.content_hash,
        "children": [
            {
                "id": child.id,
                "heading": child.heading
            }
            for child in node.children
        ]
    }

    db.close()
class GenerateRequest(BaseModel):
    context: str
    question: str


@router.post("/generate")
def generate(request: GenerateRequest):

    answer = generate_answer(
        request.context,
        request.question
    )

    return {
        "answer": answer
    }

@router.get("/search")
def search(q: str):

    db: Session = SessionLocal()

    nodes = db.query(Node).filter(
        or_(
            Node.heading.ilike(f"%{q}%"),
            Node.body.ilike(f"%{q}%")
        )
    ).all()

    result = []

    for node in nodes:

        result.append({
            "id": node.id,
            "heading": node.heading,
            "body": node.body
        })

    db.close()

    return result

class SelectionRequest(BaseModel):
    name: str
    version_id: int
    node_ids: list[int]


@router.post("/selection")
def create_selection(request: SelectionRequest):

    db: Session = SessionLocal()

    selection = Selection(
        name=request.name,
        version_id=request.version_id,
        node_ids=",".join(map(str, request.node_ids))
    )

    db.add(selection)
    db.commit()
    db.refresh(selection)

    db.close()

    return {
        "message": "Selection created successfully",
        "selection_id": selection.id
    }

@router.get("/staleness/{selection_id}")
def check_staleness(selection_id: int):

    db: Session = SessionLocal()

    selection = db.query(Selection).filter(
        Selection.id == selection_id
    ).first()

    if selection is None:
        db.close()
        raise HTTPException(
            status_code=404,
            detail="Selection not found"
        )

    node_ids = [
        int(x)
        for x in selection.node_ids.split(",")
    ]

    report = []

    for node_id in node_ids:

        node = db.query(Node).filter(
            Node.id == node_id
        ).first()

        if node is None:
            continue

        current_hash = hashlib.sha256(
            (node.heading + (node.body or "")).encode("utf-8")
        ).hexdigest()

        report.append({
            "node_id": node.id,
            "heading": node.heading,
            "stored_hash": node.content_hash,
            "current_hash": current_hash,
            "stale": node.content_hash != current_hash
        })

    db.close()

    return report

@router.get("/")
def home():
    return {
        "project": "Tri9T AI Assignment",
        "status": "running",
        "features": [
            "PDF Parsing",
            "SQLite",
            "Search",
            "Selection",
            "LLM",
            "Staleness Detection"
        ]
    }
