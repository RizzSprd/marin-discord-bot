
import asyncio
import logging

from discord.ext import voice_recv

from voice.audioRecorder import AudioRecorder
from voice.audioPlayer import AudioPlayer
from ai.conversationHandler import ConversationHandler


logger = logging.getLogger(__name__)


class MarinAudioSink(voice_recv.AudioSink):

    def __init__(self, loop, voice_client, text_channel):
        super().__init__()

        self.loop = loop
        self.marin_voice_client = voice_client
        self.text_channel = text_channel

        self.is_closed = False
        self.logged_users = set()
        self.transcription_tasks = set()

        self.recorder = AudioRecorder(
            self.schedule_transcription
        )

        self.audio_player = AudioPlayer(
            loop,
            voice_client
        )

        self.conversation_handler = ConversationHandler(
            self,
            self.audio_player
        )

        self.silence_monitor_task = loop.create_task(
            self.recorder.monitor_silence()
        )

    def wants_opus(self) -> bool:
        return False

    # RECEIVE DISCORD AUDIO
    def write(self, user, data):

        if self.is_closed:
            return

        if user is None or not data.pcm:
            return

        if user.id not in self.logged_users:
            self.logged_users.add(user.id)

            logger.info(
                "Speaker terdeteksi: %s",
                user.name
            )

        self.recorder.write(data.pcm)

    # SCHEDULE TRANSCRIPTION
    def schedule_transcription(self, audio_path):

        def create_task():

            if self.is_closed:
                return

            task = asyncio.create_task(
                self.conversation_handler.transcribe_file(
                    audio_path
                )
            )

            self.transcription_tasks.add(task)
            task.add_done_callback(self.transcription_tasks.discard)

        try:
            self.loop.call_soon_threadsafe(create_task)

        except RuntimeError:
            logger.exception(
                "Gagal menjadwalkan proses transkripsi."
            )

    # RESTART LISTENING
    async def start_listening(self):

        voice_client = self.marin_voice_client

        if not voice_client.is_connected():
            return

        try:
            if voice_client.is_listening():
                return

            new_sink = MarinAudioSink(
                self.loop,
                voice_client,
                self.text_channel
            )

            voice_client.listen(new_sink)

            logger.info("Marin kembali mendengarkan.")

        except Exception:
            logger.exception("Gagal mengaktifkan listening.")

    # CLEANUP
    def cleanup(self):

        if self.is_closed:
            return

        self.is_closed = True

        self.recorder.cleanup()

        if not self.silence_monitor_task.done():
            try:
                self.loop.call_soon_threadsafe(
                    self.silence_monitor_task.cancel
                )
            except RuntimeError:
                logger.debug("Event loop sudah tidak aktif.")

        logger.debug("MarinAudioSink cleanup selesai.")
