
import asyncio
import logging
import time

from pathlib import Path

from ai.speechToText import transcribe_audio
from ai.aiConversation import generate_response


logger = logging.getLogger(__name__)


class ConversationHandler:

    def __init__(self, sink, audio_player):

        self.sink = sink
        self.audio_player = audio_player

        self.response_lock = asyncio.Lock()

    async def transcribe_file(self, audio_path):

        async with self.response_lock:

            try:
                logger.info("Memulai proses percakapan.")

                # SPEECH TO TEXT
                stt_start = time.perf_counter()

                user_text = await asyncio.to_thread(
                    transcribe_audio,
                    str(audio_path)
                )

                stt_time = time.perf_counter() - stt_start

                logger.info(
                    "Transkripsi selesai dalam %.2f detik.",
                    stt_time
                )

                if not user_text or not user_text.strip():
                    logger.info("Tidak ada ucapan yang terdeteksi.")
                    return

                # AI RESPONSE
                ai_start = time.perf_counter()

                response = await asyncio.to_thread(
                    generate_response,
                    user_text
                )

                ai_time = time.perf_counter() - ai_start

                logger.info(
                    "AI selesai menghasilkan respons dalam %.2f detik.",
                    ai_time
                )

                if not response:
                    logger.warning("AI tidak menghasilkan respons.")
                    return

                japanese = response.get("japanese", "").strip()
                indonesian = response.get("indonesian", "").strip()

                if not japanese:
                    logger.warning("Respons bahasa Jepang kosong.")
                    return

                # SEND DISCORD MESSAGE
                if self.sink.text_channel:

                    message = japanese

                    if indonesian:
                        message += f"\n-# {indonesian}"

                    await self.sink.text_channel.send(message)

                # TEXT TO SPEECH
                await self.audio_player.speak_response(japanese)

                logger.info("Proses percakapan selesai.")

            except Exception:
                logger.exception("Proses percakapan gagal.")

            finally:

                await self.delete_audio_file(audio_path)

                await self.sink.start_listening()

    # DELETE TEMPORARY AUDIO
    @staticmethod
    async def delete_audio_file(audio_path):

        audio_path = Path(audio_path)

        for attempt in range(10):

            try:
                if audio_path.exists():
                    audio_path.unlink()

                return

            except PermissionError:

                if attempt < 9:
                    await asyncio.sleep(0.3)

            except OSError:
                logger.exception("Gagal menghapus file audio sementara.")
                return

        logger.warning(
            "File audio sementara tidak berhasil dihapus: %s",
            audio_path.name
        )
