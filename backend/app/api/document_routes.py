from fastapi import APIRouter, UploadFile, File
from app.services.document_service import process_document
from app.database.database import SessionLocal
from app.models.document_history import DocumentHistory

import os

router = APIRouter()


@router.post("/upload/pdf")
async def upload_pdf(
    file: UploadFile = File(...)
):

    upload_dir = "uploads"

    os.makedirs(
        upload_dir,
        exist_ok=True
    )

    file_path = os.path.join(
        upload_dir,
        file.filename
    )

    with open(file_path, "wb") as f:

        f.write(
            await file.read()
        )

    chunks = process_document(
        file_path
    )

    db = SessionLocal()

    history = DocumentHistory(
        user_id=1,
        source_type="pdf",
        source_name=file.filename,
        content=file_path
    )

    db.add(history)
    db.commit()

    return {
        "message": "PDF uploaded successfully",
        "chunks_stored": chunks,
        "file_name": file.filename
    }