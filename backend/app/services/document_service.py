from app.services.pdf_service import extract_pdf_text
from app.services.chunk_service import create_chunks
from app.services.embedding_service import create_embedding
from app.services.vector_service import (
    store_embedding,
    collection
)


def process_document(file_path: str):

    print("\n===== PDF PROCESSING STARTED =====")

    try:
        collection.delete(
            where={
                "source_type": "pdf"
            }
        )
        print("Old PDF data deleted")
    except Exception as e:
        print("Delete Error:", e)

    text = extract_pdf_text(file_path)

    print("TEXT LENGTH:", len(text))

    chunks = create_chunks(text)

    print("TOTAL CHUNKS:", len(chunks))

    for index, chunk in enumerate(chunks):

        print(f"Storing chunk {index}")

        embedding = create_embedding(chunk)

        store_embedding(
            doc_id=f"{file_path}_{index}",
            text=chunk,
            embedding=embedding,
            source_type="pdf"
        )

    print("===== PDF PROCESSING COMPLETE =====")

    return len(chunks)