from fastapi import APIRouter

from app.schemas.interview import (
    InterviewRequest
)

from app.services.interview_service import (
    generate_interview_questions
)

router = APIRouter()


@router.post("/pdf/interview")
def pdf_interview(
    request: InterviewRequest
):

    questions = generate_interview_questions(
        difficulty=request.difficulty,
        previous_questions=request.previous_questions,
        source_type="pdf"
    )

    return {
        "source": "pdf",
        "difficulty": request.difficulty,
        "questions": questions
    }


@router.post("/youtube/interview")
def youtube_interview(
    request: InterviewRequest
):

    questions = generate_interview_questions(
        difficulty=request.difficulty,
        previous_questions=request.previous_questions,
        source_type="youtube"
    )

    return {
        "source": "youtube",
        "difficulty": request.difficulty,
        "questions": questions
    }


@router.post("/website/interview")
def website_interview(
    request: InterviewRequest
):

    questions = generate_interview_questions(
        difficulty=request.difficulty,
        previous_questions=request.previous_questions,
        source_type="website"
    )

    return {
        "source": "website",
        "difficulty": request.difficulty,
        "questions": questions
    }