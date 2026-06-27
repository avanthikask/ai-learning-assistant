from app.services.youtube_service import (
    extract_youtube_text
)

from app.services.chunk_service import (
    create_chunks
)

from app.services.embedding_service import (
    create_embedding
)

from app.services.vector_service import (
    store_embedding,
    collection
)


def process_youtube(url):

    try:
        collection.delete(
            where={
                "source_type": "youtube"
            }
        )
    except Exception:
        pass

    text = extract_youtube_text(url)

    chunks = create_chunks(text)

    for index, chunk in enumerate(chunks):

        embedding = create_embedding(chunk)

        store_embedding(
            doc_id=f"{url}_{index}",
            text=chunk,
            embedding=embedding,
            source_type="youtube"
        )

    return len(chunks)