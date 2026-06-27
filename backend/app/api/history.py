from fastapi import APIRouter
from app.database.database import SessionLocal
from app.models.document_history import DocumentHistory

router = APIRouter()


@router.get("/history")
def get_history():

    db = SessionLocal()

    history = db.query(
        DocumentHistory
    ).all()

    results = []

    for item in history:

        results.append(
            {
                "id": item.id,
                "user_id": item.user_id,
                "source_type": item.source_type,
                "source_name": item.source_name
            }
        )

    return results