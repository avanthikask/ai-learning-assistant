from fastapi import APIRouter

from app.services.resume_service import (
    generate_resume_questions,
    evaluate_answer
)

router = APIRouter()


@router.post("/resume/questions")
def resume_questions():

    return {
        "questions": generate_resume_questions()
    }


@router.post("/resume/evaluate")
def resume_evaluate(
    question: str,
    answer: str
):

    return {
        "evaluation": evaluate_answer(
            question,
            answer
        )
    }