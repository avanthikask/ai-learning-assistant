from app.services.pdf_service import extract_pdf_text
from app.services.chunk_service import create_chunks


text = extract_pdf_text(
    "sample_files/Avanthika Suresh Resume(2026).pdf"
)

chunks = create_chunks(text)

print(f"Total Chunks: {len(chunks)}")

print("\nFIRST CHUNK:\n")

print(chunks[0])