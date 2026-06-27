from app.services.vector_service import (
    search_embeddings,
    collection
)

from app.services.embedding_service import (
    create_embedding
)

from app.services.generation_service import (
    generate_response
)


def generate_resume_questions():

    try:

        debug_data = collection.get(
            where={
                "source_type": "pdf"
            }
        )

        documents = debug_data.get(
            "documents",
            []
        )

        if not documents:

            return """
No PDF chunks found in ChromaDB.

Resume upload did not store embeddings.

Upload the resume again.
"""

        context = "\n\n".join(documents)

        prompt = f"""
You are a Senior FAANG Technical Recruiter.

Using ONLY the resume below.

Generate exactly 10 interview questions.

Focus on:

- Projects
- Skills
- Experience
- Technologies
- Achievements
- Architecture Decisions
- Technical Challenges

Return only questions.

Resume:

{context}
"""

        return generate_response(prompt)

    except Exception as e:

        return f"Resume Error: {str(e)}"


def evaluate_answer(
    question,
    answer
):

    prompt = f"""
You are a Senior Technical Interviewer.

Question:

{question}

Candidate Answer:

{answer}

Evaluate the answer.

Provide:

Score: x/10

Strengths

Weaknesses

Missing Points

Improved Answer
"""

    return generate_response(prompt)