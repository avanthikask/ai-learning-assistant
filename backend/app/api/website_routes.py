from fastapi import APIRouter

from app.services.website_document_service import (
    process_website
)

from app.database.database import SessionLocal
from app.models.document_history import DocumentHistory


router = APIRouter()


@router.post("/upload/website")
def upload_website(url: str):

    chunks = process_website(url)

    db = SessionLocal()

    history = DocumentHistory(
        user_id=1,
        source_type="website",
        source_name=url,
        content=url
    )

    db.add(history)
    db.commit()

    return {
        "message": "Website processed",
        "chunks_stored": chunks
    }