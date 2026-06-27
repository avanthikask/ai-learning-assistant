from app.services.youtube_download_service import (
    download_audio
)

audio_file = download_audio(
    "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
)

print(audio_file)