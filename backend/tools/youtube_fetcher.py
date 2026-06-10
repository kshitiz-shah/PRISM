from youtube_transcript_api import YouTubeTranscriptApi
import re

def get_transcript(url: str) -> str:
    # extract video ID from URL
    match = re.search(r'(?:v=|youtu\.be/)([\w\-]+)', url)
    if not match:
        return "Could not extract video ID from URL."
    
    video_id = match.group(1)

    try:
        transcript = YouTubeTranscriptApi.get_transcript(video_id)
        text = " ".join([t["text"] for t in transcript])
        return text
    except Exception as e:
        return f"Could not fetch transcript: {str(e)}"