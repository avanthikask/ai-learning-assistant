from app.services.youtube_audio_service import (
    transcribe_audio
)

text = transcribe_audio(
    "downloads/audio"
)

print(text[:2000])