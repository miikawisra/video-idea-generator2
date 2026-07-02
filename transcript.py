from groq import Groq
import sys
import os
from dotenv import load_dotenv
import subprocess

load_dotenv()

video = sys.argv[1]
srt_file = sys.argv[2]

client = Groq(api_key = os.getenv("GROQ_API_KEY"))


subprocess.run([
    r"C:\ffmpeg\bin\ffmpeg.exe",
    "-y",
    "-i", video,
    "-vn",
    "-ac", "1",
    "-ar", "16000",
    "-acodec", "libmp3lame",
    "-ab", "64k",
    "temp.mp3"
], check=True)

print("FFmpeg valmis")

print("Lähetetään Groq API:lle...")

with open("temp.mp3", "rb") as f:
    transcription = client.audio.transcriptions.create(
        file=f,
        model="whisper-large-v3-turbo",
        language="fi",
        response_format="text"
    )

print("Groq vastasi")

text = transcription if isinstance(transcription, str) else transcription.text

with open(srt_file, "w", encoding="utf-8") as f:
    f.write(text)

os.remove("temp.mp3")

print("Valmis!")

ideas_file = srt_file.replace(".srt", "_ideas.txt")

with open(srt_file, "r", encoding="utf-8") as f:
    transcript = f.read()

prompt = f"""
You are a Finnish content strategist.

Respond ONLY in Finnish.

Analyze the transcript and generate:

1. Main topic
2. Target audience
3. 10 viral video ideas
4. 10 hooks
5. 5 video titles

Transcript:
{transcript}
"""

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {"role": "user", "content": prompt}
    ]
)

result = response.choices[0].message.content

with open(ideas_file, "w", encoding="utf-8") as f:
    f.write(result)

print("===== AI RESPONSE =====")
print(result)
print("===== END AI RESPONSE =====")

print("DONE")