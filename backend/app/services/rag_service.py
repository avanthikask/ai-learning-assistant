from app.services.embedding_service import create_embedding
from app.services.vector_service import search_embeddings
from app.services.generation_service import generate_answer


def answer_question(question):

    query_embedding = create_embedding(question)

    results = search_embeddings(query_embedding)

    chunks = results["documents"][0]

    print("\nRETRIEVED CHUNKS:\n")

    for chunk in chunks:
        print(chunk[:300])
        print("\n" + "=" * 50 + "\n")

    context = "\n\n".join(chunks)

    answer = generate_answer(
        context=context,
        question=question
    )

    return answer