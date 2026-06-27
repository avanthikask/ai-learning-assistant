from app.services.vector_service import search_embeddings
from app.services.embedding_service import create_embedding
from app.services.generation_service import generate_response


def generate_interview_questions(
    difficulty: str,
    previous_questions: str = "",
    source_type: str = "pdf"
):

    query_embedding = create_embedding(
        "important interview topics practical applications"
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
Generate beginner interview questions.
Focus on understanding and explaining concepts.
"""

    elif difficulty == "Intermediate":

        difficulty_prompt = """
Generate scenario-based practical interview questions.
"""

    elif difficulty == "Advanced":

        difficulty_prompt = """
Generate advanced engineering interview questions.

Questions must be based on realistic production scenarios.
"""

    elif difficulty == "FAANG":

        difficulty_prompt = """
Generate FAANG-style system design and scenario questions.

Questions must feel like real Google, Meta,
Amazon, Apple or Netflix interviews.
"""

    prompt = f"""
Use ONLY the provided context.

{difficulty_prompt}

PREVIOUS QUESTIONS:

{previous_questions}

IMPORTANT:

Generate 20 questions.

Every question must include a detailed answer.

Questions must be scenario-based whenever possible.

Format:

Q:
A:

Context:

{context}
"""

    return generate_response(prompt)