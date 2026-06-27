from app.services.pdf_service import extract_pdf_text
from app.services.chunk_service import create_chunks
from app.services.embedding_service import create_embedding
from app.services.vector_service import (
    store_embedding,
    search_embeddings
)

# Extract PDF text
text = extract_pdf_text(
    "sample_files/Avanthika Suresh Resume(2026).pdf"
)

# Create chunks
chunks = create_chunks(text)

# Store chunks in ChromaDB
for index, chunk in enumerate(chunks):

    embedding = create_embedding(chunk)

    store_embedding(
        doc_id=f"chunk_{index}",
        text=chunk,
        embedding=embedding
    )

print("Chunks Stored Successfully")

# Search Query
query = "What internships does Avanthika have?"

query_embedding = create_embedding(query)

results = search_embeddings(query_embedding)

print("\nSEARCH RESULTS:\n")

for document in results["documents"][0]:
    print(document)
    print("\n" + "=" * 50 + "\n")