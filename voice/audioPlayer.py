
import asyncio
import logging
import time

import discord

from datetime import datetime
from pathlib import Path

from voice.ttsClient import generate_speech
from voice.audioConfig import AUDIO_OUTPUT_DIR


logger = logging.getLogger(__name__)


class AudioPlayer:

    def __init__(self, loop, voice_client):
        self.loop = loop
        self.voice_client = voice_client

    async def speak_response(self, text):

        voice_client = self.voice_client

        if not voice_client.is_connected():
            logger.warning("Voice client tidak terhubung.")
            return

        audio_path = None
        source = None

        pipeline_start = time.perf_counter()

        fish_time = 0
        preparation_time = 0
        playback_time = 0

        try:
            if voice_client.is_listening():
                voice_client.stop_listening()

            logger.info("Memulai proses pemutaran suara Marin.")

            # 1. FISH AUDIO TTS
            fish_start = time.perf_counter()

            fish_audio = await generate_speech(text)

            fish_time = time.perf_counter() - fish_start

            logger.info(
                "Fish Audio selesai dalam %.2f detik | Ukuran: %s bytes",
                fish_time,
                f"{len(fish_audio):,}"
            )

            # 2. PREPARE AUDIO
            preparation_start = time.perf_counter()

            output_dir = Path(AUDIO_OUTPUT_DIR)
            output_dir.mkdir(parents=True, exist_ok=True)

            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
            audio_path = output_dir / f"marin_{timestamp}.mp3"

            audio_path.write_bytes(fish_audio)

            source = discord.FFmpegPCMAudio(str(audio_path))

            preparation_time = time.perf_counter() - preparation_start

            logger.info(
                "Persiapan audio selesai dalam %.2f detik.",
                preparation_time
            )

            # 3. DISCORD PLAYBACK
            playback_done = self.loop.create_future()

            def after_playback(error):

                def finish():
                    if not playback_done.done():
                        playback_done.set_result(error)

                self.loop.call_soon_threadsafe(finish)

            latency_before_playback = time.perf_counter() - pipeline_start

            logger.info(
                "Marin mulai berbicara | Latency sebelum playback: %.2f detik",
                latency_before_playback
            )

            playback_start = time.perf_counter()

            voice_client.play(
                source,
                after=after_playback
            )

            playback_error = await playback_done

            playback_time = time.perf_counter() - playback_start

            if playback_error:
                logger.error("Playback error: %s", playback_error)
            else:
                logger.info(
                    "Playback selesai dalam %.2f detik.",
                    playback_time
                )

            # 4. SUMMARY
            total_time = time.perf_counter() - pipeline_start

            logger.info(
                "Ringkasan latency | Fish Audio: %.2fs | "
                "Persiapan: %.2fs | Playback: %.2fs | "
                "Latency sebelum suara: %.2fs | Total: %.2fs",
                fish_time,
                preparation_time,
                playback_time,
                latency_before_playback,
                total_time
            )

        except Exception:
            logger.exception("Pemutaran suara gagal.")

        finally:
            if source is not None:
                source.cleanup()

            if audio_path is not None:
                asyncio.create_task(
                    self.delete_audio_later(audio_path)
                )

    async def delete_audio_later(self, audio_path: Path):

        for attempt in range(20):
            await asyncio.sleep(1)

            try:
                if audio_path.exists():
                    audio_path.unlink()

                logger.debug(
                    "File audio berhasil dihapus: %s",
                    audio_path
                )
                return

            except PermissionError:
                continue

            except OSError:
                logger.exception(
                    "Gagal menghapus file audio: %s",
                    audio_path
                )
                return

        logger.warning(
            "File audio masih terkunci setelah beberapa percobaan: %s",
            audio_path
        )
