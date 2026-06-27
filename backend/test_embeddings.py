from app.services.embedding_service import create_embedding

embedding = create_embedding(
    "Machine Learning is awesome"
)

print(type(embedding))

print(f"Vector Length: {len(embedding)}")

print("\nFirst 10 values:\n")

print(embedding[:10])