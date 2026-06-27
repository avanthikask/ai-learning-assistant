import chromadb

client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = client.get_or_create_collection(
    name="learning_assistant"
)


def delete_source_data(
    source_type: str
):

    try:

        results = collection.get(
            where={
                "source_type": source_type
            }
        )

        ids = results.get(
            "ids",
            []
        )

        if ids:

            collection.delete(
                ids=ids
            )

    except Exception as e:

        print(
            f"Delete Error: {e}"
        )


def store_embedding(
    doc_id: str,
    text: str,
    embedding: list,
    source_type: str
):

    collection.add(
        ids=[doc_id],
        documents=[text],
        embeddings=[embedding],
        metadatas=[
            {
                "source_type": source_type
            }
        ]
    )


def search_embeddings(
    query_embedding: list,
    source_type: str,
    n_results: int = 5
):

    return collection.query(
        query_embeddings=[
            query_embedding
        ],
        n_results=n_results,
        where={
            "source_type": source_type
        }
    )