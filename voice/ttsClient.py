import os
import aiohttp

from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("FISH_API_KEY")
REFERENCE_ID = "53cfcc94d26a4b148f8e7712d288aa57"

if not API_KEY:
    raise ValueError("FISH_API_KEY belum diisi di .env")
if not REFERENCE_ID:
    raise ValueError("FISH_REFERENCE_ID belum diisi di .env")

TTS_URL = "https://api.fish.audio/v1/tts"
MODEL = "s3-pro-free"

async def generate_speech(text: str) -> bytes:
    timeout = aiohttp.ClientTimeout(total=180)
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
        "model": MODEL
    }
    payload = {
        "text": text,
        "reference_id": REFERENCE_ID,
        "format": "mp3"
    }

    async with aiohttp.ClientSession(
        timeout=timeout
    ) as session:
        async with session.post(
            TTS_URL,
            headers=headers,
            json=payload
        ) as response:
            response.raise_for_status()
            return await response.read()