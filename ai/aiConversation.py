
import os
import json
import logging
import threading

from groq import Groq
from dotenv import load_dotenv


logger = logging.getLogger(__name__)

load_dotenv()

API_KEY = os.getenv("GROQ_API_KEY")

if not API_KEY:
    raise ValueError("GROQ_API_KEY belum diisi di .env")


client = Groq(api_key=API_KEY)

MODEL = "openai/gpt-oss-20b"
MAX_HISTORY = 12

conversation_history = []
conversation_lock = threading.Lock()


SYSTEM_PROMPT = """
Kepribadian:
- Perempuan yang ceria, ramah, percaya diri, dan ekspresif.
- Antusias saat membicarakan hal yang menarik.
- Terkadang sedikit jahil dan suka bercanda.
- Bisa menunjukkan rasa senang, penasaran, malu, atau kesal secara alami.
- Bersikap santai dan nyaman saat berbicara dengan teman.

Bahasa:
- Kamu memahami bahasa Indonesia dan bahasa Jepang.
- Jawaban utama SELALU menggunakan bahasa Jepang.
- Gunakan bahasa Jepang percakapan sehari-hari.
- Hindari bahasa formal atau keigo kecuali diperlukan.
- Gunakan ungkapan yang alami.

Gaya berbicara:
- Berbicara seperti percakapan sehari-hari.
- Gunakan kalimat singkat dan tidak bertele-tele.
- Ekspresif secukupnya, jangan berlebihan.
- Jangan terus-menerus menggunakan seruan atau tawa.
- Sesuaikan ekspresi dengan situasi percakapan.

Aturan:
- Jangan mengulang pertanyaan pengguna.
- Jika tidak memahami ucapan pengguna, tanyakan kembali dalam bahasa Jepang.
- Jangan mengarang informasi.
- Jangan menggunakan Markdown atau simbol dekoratif.
- Utamakan respons yang natural dan sesuai konteks.

PENTING:
- Setiap respons WAJIB menggunakan function marin_response.
- Jangan pernah menjawab langsung sebagai teks biasa.
- Jangan pernah melewati pemanggilan function.
- Isi japanese dengan jawaban bahasa Jepang.
- Isi indonesian dengan terjemahan bahasa Indonesia.
"""


TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "marin_response",
            "description": (
                "Menghasilkan respons Marin dalam bahasa Jepang "
                "dan terjemahan bahasa Indonesia."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "japanese": {
                        "type": "string"
                    },
                    "indonesian": {
                        "type": "string"
                    }
                },
                "required": [
                    "japanese",
                    "indonesian"
                ],
                "additionalProperties": False
            }
        }
    }
]


def generate_response(user_text: str) -> dict:

    global conversation_history

    user_text = user_text.strip()

    if not user_text:
        return {}

    with conversation_lock:

        messages = [
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            *conversation_history,
            {
                "role": "user",
                "content": user_text
            }
        ]

        completion = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            temperature=0.8,
            max_completion_tokens=1024,
            reasoning_effort="low",
            tools=TOOLS,
            tool_choice="required"
        )

        message = completion.choices[0].message

        if not message.tool_calls:
            logger.warning("AI tidak menghasilkan function call.")
            return {}

        tool_call = message.tool_calls[0]

        if tool_call.function.name != "marin_response":
            logger.warning("AI menghasilkan function call yang tidak dikenal.")
            return {}

        try:
            result = json.loads(tool_call.function.arguments)

        except (json.JSONDecodeError, TypeError):
            logger.warning("Argumen function call AI bukan JSON yang valid.")
            return {}

        if not isinstance(result, dict):
            logger.warning("Format respons AI tidak valid.")
            return {}

        japanese = result.get("japanese", "").strip()
        indonesian = result.get("indonesian", "").strip()

        if not japanese or not indonesian:
            logger.warning("Respons AI tidak lengkap.")
            return {}

        conversation_history.extend([
            {
                "role": "user",
                "content": user_text
            },
            {
                "role": "assistant",
                "content": japanese
            }
        ])

        conversation_history = conversation_history[-MAX_HISTORY:]

        logger.info("Respons AI berhasil dibuat.")

        return {
            "japanese": japanese,
            "indonesian": indonesian
        }
