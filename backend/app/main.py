from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI
from app.api.document_routes import router as document_router
from app.api.summary_routes import router as summary_router
from app.api.interview import router as interview_router
from app.api.flashcards import router as flashcards_router
from app.api.resume import router as resume_router
from app.api.website_routes import router as website_router
from app.api.youtube_routes import (
    router as youtube_router
)
from app.api.auth import router as auth_router
from app.api.history import router as history_router
app = FastAPI()

print("CORS VERSION OF MAIN.PY LOADED")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(document_router)
app.include_router(summary_router)
app.include_router(interview_router)
app.include_router(flashcards_router)
app.include_router(resume_router)
app.include_router(website_router)
app.include_router(youtube_router)
app.include_router(history_router)
app.include_router(
    auth_router,
    tags=["Authentication"]
)

@app.get("/")
def health():

    return {
        "status": "healthy"
    }