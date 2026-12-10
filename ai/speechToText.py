import os
import logging
from pathlib import Path
from groq import Groq
from dotenv import load_dotenv

logger = logging.getLogger(__name__)
load_dotenv()

API_KEY = os.getenv("GROQ_API_KEY")

if not API_KEY:
    raise ValueError("GROQ_API_KEY belum diisi di .env")

client = Groq(api_key=API_KEY)
MODEL = "whisper-large-v3-turbo"

def transcribe_audio(audio_path: str) -> str:
    path = Path(audio_path)

    try:
        with path.open("rb") as audio_file:

            transcription = client.audio.transcriptions.create(
                file=(path.name, audio_file),
                model=MODEL,
                response_format="text"
            )
        return transcription.strip()

    except Exception:
        logger.exception("Gagal melakukan transkripsi audio.")
        raise