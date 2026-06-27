from app.services.flashcard_service import generate_flashcards

cards = generate_flashcards(
    "machine learning"
)

print(cards)