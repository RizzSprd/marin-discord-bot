
import asyncio
import logging
import struct
import threading
import time
import wave

from collections import deque
from datetime import datetime
from pathlib import Path

import webrtcvad

from voice.audioConfig import (
    SAMPLE_RATE,
    SAMPLE_WIDTH,
    FRAME_SIZE,
    SILENCE_LIMIT,
    SILENCE_TIMEOUT,
    PRE_ROLL_FRAMES,
    MIN_SPEECH_FRAMES,
    MAX_AUDIO_FRAMES,
    VAD_MODE,
    AUDIO_OUTPUT_DIR,
)


logger = logging.getLogger(__name__)


class AudioRecorder:

    def __init__(self, on_recording_finished):
        self.on_recording_finished = on_recording_finished

        self.state_lock = threading.RLock()
        self.vad = webrtcvad.Vad(VAD_MODE)

        self.pre_roll = deque(maxlen=PRE_ROLL_FRAMES)

        self.recording = False
        self.audio_frames = []
        self.speech_frames = 0
        self.silence_frames = 0
        self.last_speech_time = None

        self.pending_audio = bytearray()
        self.is_closed = False

    # STEREO TO MONO
    @staticmethod
    def stereo_to_mono(pcm):
        samples = struct.iter_unpack("<hh", pcm)
        mono = bytearray()

        for left, right in samples:
            value = (left + right) // 2
            mono.extend(struct.pack("<h", value))

        return bytes(mono)

    # RECEIVE PCM
    def write(self, pcm):
        if self.is_closed or not pcm:
            return

        self.pending_audio.extend(pcm)

        while len(self.pending_audio) >= FRAME_SIZE:
            stereo_frame = bytes(self.pending_audio[:FRAME_SIZE])
            del self.pending_audio[:FRAME_SIZE]

            mono_frame = self.stereo_to_mono(stereo_frame)

            try:
                is_speech = self.vad.is_speech(
                    mono_frame,
                    SAMPLE_RATE
                )

            except Exception:
                logger.exception("VAD gagal memproses audio.")
                continue

            self.process_frame(mono_frame, is_speech)

    # PROCESS VAD FRAME
    def process_frame(self, frame, is_speech):

        with self.state_lock:

            if self.is_closed:
                return

            if not self.recording:
                self.pre_roll.append(frame)

                if is_speech:
                    self.recording = True
                    self.audio_frames = list(self.pre_roll)

                    self.speech_frames = 1
                    self.silence_frames = 0
                    self.last_speech_time = time.monotonic()

                    logger.info("Suara terdeteksi.")

                return

            self.audio_frames.append(frame)

            if is_speech:
                self.speech_frames += 1
                self.silence_frames = 0
                self.last_speech_time = time.monotonic()

            else:
                self.silence_frames += 1

            if len(self.audio_frames) >= MAX_AUDIO_FRAMES:
                logger.info("Batas durasi audio tercapai.")
                self.finish_recording()
                return

            if self.silence_frames >= SILENCE_LIMIT:
                logger.debug("Batas frame diam tercapai.")
                self.finish_recording()

    # SILENCE MONITOR
    async def monitor_silence(self):

        try:
            while not self.is_closed:
                await asyncio.sleep(0.05)

                with self.state_lock:

                    if not self.recording:
                        continue

                    if self.last_speech_time is None:
                        continue

                    elapsed = (
                        time.monotonic() - self.last_speech_time
                    )

                    if elapsed >= SILENCE_TIMEOUT:
                        logger.debug("Silence timeout tercapai.")
                        self.finish_recording()

        except asyncio.CancelledError:
            raise

    # FINISH RECORDING
    def finish_recording(self):

        with self.state_lock:

            if not self.recording:
                return

            frames = self.audio_frames
            speech_frames = self.speech_frames

            self.recording = False
            self.audio_frames = []
            self.speech_frames = 0
            self.silence_frames = 0
            self.last_speech_time = None

            self.pre_roll.clear()

            if speech_frames < MIN_SPEECH_FRAMES:
                logger.debug("Audio terlalu singkat, dilewati.")
                return

            audio_path = self.save_audio(frames)

            if audio_path is None:
                return

            self.on_recording_finished(audio_path)

    # SAVE WAV
    @staticmethod
    def save_audio(frames):

        output_dir = Path(AUDIO_OUTPUT_DIR)
        output_dir.mkdir(parents=True, exist_ok=True)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
        audio_path = output_dir / f"input_{timestamp}.wav"

        try:
            with wave.open(str(audio_path), "wb") as wav_file:
                wav_file.setnchannels(1)
                wav_file.setsampwidth(SAMPLE_WIDTH)
                wav_file.setframerate(SAMPLE_RATE)
                wav_file.writeframes(b"".join(frames))

            logger.info("Rekaman audio tersimpan: %s", audio_path)
            return audio_path

        except Exception:
            logger.exception("Gagal menyimpan rekaman audio.")
            return None

    # CLEANUP
    def cleanup(self):

        with self.state_lock:

            if self.recording and self.audio_frames:
                self.finish_recording()

            self.is_closed = True

            self.pending_audio.clear()
            self.pre_roll.clear()
            self.audio_frames.clear()

            logger.debug("AudioRecorder cleanup selesai.")
