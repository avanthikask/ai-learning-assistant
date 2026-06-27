from app.services.document_service import process_document

count = process_document(
    "sample_files/Avanthika Suresh Resume(2026).pdf"
)

print(f"{count} chunks stored")