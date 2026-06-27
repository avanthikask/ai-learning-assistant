from app.services.vector_service import search_embeddings
from app.services.embedding_service import create_embedding

from groq import Groq

from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def generate_summary(
    source_type="pdf"
):

    query_embedding = create_embedding(
        "main concepts important topics key ideas"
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

    prompt = f"""
You are an expert educator.

Use ONLY the context below.

Create a detailed study summary.

Format:

# Overview

# Key Concepts

# Important Definitions

# Main Ideas

# Advantages

# Limitations

# Interview Takeaways

Context:

{context}
"""

    response = client.chat.completions.create(
         model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3
    )

    return response.choices[0].message.content