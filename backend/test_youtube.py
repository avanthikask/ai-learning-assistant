from youtube_transcript_api import YouTubeTranscriptApi

video_id = "3DD1eL1EnxXQ"

api = YouTubeTranscriptApi()

transcript = api.fetch(video_id)

print(transcript)