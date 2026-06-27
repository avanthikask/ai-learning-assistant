from fastapi import APIRouter

from app.schemas.flashcards import (
    FlashcardRequest
)

from app.services.flashcard_service import (
    generate_flashcards
)

router = APIRouter()


@router.post("/pdf/flashcards")
def pdf_flashcards(
    request: FlashcardRequest
):

    cards = generate_flashcards(
        difficulty=request.difficulty,
        previous_flashcards=request.previous_flashcards,
        source_type="pdf"
    )

    return {
        "source": "pdf",
        "difficulty": request.difficulty,
        "flashcards": cards
    }


@router.post("/youtube/flashcards")
def youtube_flashcards(
    request: FlashcardRequest
):

    cards = generate_flashcards(
        difficulty=request.difficulty,
        previous_flashcards=request.previous_flashcards,
        source_type="youtube"
    )

    return {
        "source": "youtube",
        "difficulty": request.difficulty,
        "flashcards": cards
    }


@router.post("/website/flashcards")
def website_flashcards(
    request: FlashcardRequest
):

    cards = generate_flashcards(
        difficulty=request.difficulty,
        previous_flashcards=request.previous_flashcards,
        source_type="website"
    )

    return {
        "source": "website",
        "difficulty": request.difficulty,
        "flashcards": cards
    }