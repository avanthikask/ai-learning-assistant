from fastapi import APIRouter
from app.services.youtube_document_service import process_youtube
from app.database.database import SessionLocal
from app.models.document_history import DocumentHistory

router = APIRouter()


@router.post("/upload/youtube")
def upload_youtube(url: str):

    chunks = process_youtube(url)

    db = SessionLocal()

    history = DocumentHistory(
        user_id=1,
        source_type="youtube",
        source_name=url,
        content=url
    )

    db.add(history)
    db.commit()

    return {
        "message": "YouTube processed",
        "chunks_stored": chunks
    }