from app.services.vector_service import search_embeddings
from app.services.embedding_service import create_embedding
from app.services.generation_service import generate_response


def generate_flashcards(
    difficulty: str,
    previous_flashcards: str = "",
    source_type: str = "pdf"
):

    query_embedding = create_embedding(
        "important concepts flashcards study material"
    )

    results = search_embeddings(
        query_embedding=query_embedding,
        source_type=source_type,
        n_results=5
    )

    documents = results.get("documents", [[]])[0]

    if not documents:
        return "No relevant content found."

    context = "\n\n".join(documents)

    difficulty_prompt = ""

    if difficulty == "Beginner":

        difficulty_prompt = """
Generate beginner flashcards only.

Focus on:
- definitions
- terminology
- basic concepts
- easy recall questions
"""

    elif difficulty == "Intermediate":

        difficulty_prompt = """
Generate intermediate flashcards only.

Focus on:
- applications
- workflows
- comparisons
- practical usage
"""

    elif difficulty == "Advanced":

        difficulty_prompt = """
Generate advanced flashcards only.

Focus on:
- architecture
- optimization
- limitations
- tradeoffs
- advanced techniques
"""

    elif difficulty == "Interview":

        difficulty_prompt = """
Generate interview-level flashcards.

Focus on:
- practical understanding
- scenario questions
- industry applications
"""

    prompt = f"""
You are an expert educator.

Use ONLY the provided context.

{difficulty_prompt}

PREVIOUS FLASHCARDS:

{previous_flashcards}

Generate exactly 20 flashcards.

Rules:

1. Never repeat previous flashcards.
2. Cover new concepts.
3. Use only the provided context.

Format:

Q: Question

A: Answer

Context:

{context}
"""

    return generate_response(prompt)