from app.services.youtube_download_service import (
    download_audio
)

from app.services.youtube_audio_service import (
    transcribe_audio
)


def extract_youtube_text(url):

    audio_file = download_audio(
        url
    )

    text = transcribe_audio(
        audio_file
    )

    return text