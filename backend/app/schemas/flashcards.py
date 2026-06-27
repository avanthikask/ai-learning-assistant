from pydantic import BaseModel


class FlashcardRequest(BaseModel):

    difficulty: str

    previous_flashcards: str = ""