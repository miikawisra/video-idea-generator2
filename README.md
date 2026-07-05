# 🎥 AI Video Idea Generator

AI Video Idea Generator is a web application that transforms existing videos into new content ideas using AI.

The application uploads a video, extracts the audio, transcribes it with Groq Whisper, and then analyzes the transcript with a large language model to generate fresh video ideas.

## Features

* Upload MP4 videos
* Automatic audio extraction with FFmpeg
* Finnish speech-to-text transcription using Groq Whisper
* AI-powered content analysis
* Generates:

  * Main topic
  * Target audience
  * 10 viral video ideas
  * 10 hook ideas
  * 5 video titles
* Stores uploaded videos and transcripts separately

## Tech Stack

* PHP
* Python
* MySQL
* FFmpeg
* Groq API

  * whisper-large-v3-turbo
  * llama-3.3-70b-versatile

## Project Structure

```text
/
├── uploads/
│   ├── video.mp4
│   ├── video.mp4.srt
│   └── video.mp4_ideas.txt
├── transcript.py
├── upload.php
├── config.php
├── .env
└── README.md
```

## Installation

Clone the repository

```bash
git clone https://github.com/yourusername/video-idea-generator.git
```

Install Python packages

```bash
pip install groq python-dotenv
```

Install FFmpeg

Download FFmpeg and update the path inside `transcript.py`.

Create a `.env` file

```env
GROQ_API_KEY=your_api_key_here
```

Configure your MySQL database in `config.php`.

Start Apache and MySQL using XAMPP and open the project in your browser.

## Workflow

1. Upload a video
2. FFmpeg extracts audio
3. Groq Whisper transcribes the speech
4. Transcript is saved as an `.srt` file
5. Groq Llama analyzes the transcript
6. AI-generated ideas are saved as a separate text file

## Example Output

* Video

```
uploads/myvideo.mp4
```

* Transcript

```
uploads/myvideo.mp4.srt
```

* AI Ideas

```
uploads/myvideo.mp4_ideas.txt
```

## Future Improvements

* Database support for AI-generated ideas
* Web interface for browsing transcripts
* Search across all videos
* Generate complete video scripts
* AI chatbot trained on your own video library

MIT License
