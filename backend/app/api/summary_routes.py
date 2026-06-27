from fastapi import APIRouter

from app.services.summary_service import (
    generate_summary
)

router = APIRouter()


@router.post("/pdf/summary")
def pdf_summary():

    summary = generate_summary(
        source_type="pdf"
    )

    return {
        "source": "pdf",
        "summary": summary
    }


@router.post("/website/summary")
def website_summary():

    summary = generate_summary(
        source_type="website"
    )

    return {
        "source": "website",
        "summary": summary
    }


@router.post("/youtube/summary")
def youtube_summary():

    summary = generate_summary(
        source_type="youtube"
    )

    return {
        "source": "youtube",
        "summary": summary
    }