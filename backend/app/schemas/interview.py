from pydantic import BaseModel


class InterviewRequest(BaseModel):

    difficulty: str

    previous_questions: str = ""