import yt_dlp
import os
import shutil


def download_audio(url):

    os.makedirs(
        "downloads",
        exist_ok=True
    )

    # Delete old downloads first

    for file in os.listdir(
        "downloads"
    ):

        file_path = os.path.join(
            "downloads",
            file
        )

        try:
            os.remove(file_path)
        except:
            pass

    output_path = "downloads/%(id)s"

    ydl_opts = {
        "format": "bestaudio/best",
        "outtmpl": output_path
    }

    with yt_dlp.YoutubeDL(
        ydl_opts
    ) as ydl:

        ydl.download([url])

    files = os.listdir(
        "downloads"
    )

    if not files:

        raise Exception(
            "Audio download failed"
        )

    newest_file = max(
        [
            os.path.join(
                "downloads",
                file
            )
            for file in files
        ],
        key=os.path.getctime
    )

    return newest_file