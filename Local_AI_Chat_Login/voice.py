"""On-demand local English transcription and desktop speech synthesis."""
from functools import lru_cache
from io import BytesIO
from pathlib import Path
import subprocess
import sys
import tempfile
import threading
import wave

SPEECH_MODEL = "tiny.en"
_transcribe_lock = threading.Lock()


@lru_cache(maxsize=1)
def speech_model():
    from faster_whisper import WhisperModel

    return WhisperModel(
        SPEECH_MODEL,
        device="cpu",
        compute_type="int8",
        cpu_threads=2,
        num_workers=1,
        download_root=str(Path(__file__).with_name(".speech_models")),
    )


def transcribe_audio(audio_bytes):
    # Whisper processes the audio in memory. No recording is saved to disk.
    with _transcribe_lock:
        segments, _ = speech_model().transcribe(
            BytesIO(audio_bytes),
            language="en",
            beam_size=1,
            vad_filter=True,
            condition_on_previous_text=False,
        )
        return " ".join(segment.text.strip() for segment in segments).strip()


def make_reply_audio(text):
    # An isolated worker gives the Windows speech engine its own main thread
    # and lets us stop synthesis if the desktop speech service hangs.
    with tempfile.TemporaryDirectory(prefix="local-ai-voice-") as directory:
        output = Path(directory) / "reply.wav"
        result = subprocess.run(
            [sys.executable, str(Path(__file__).with_name("voice_worker.py")), str(output)],
            input=text, text=True, capture_output=True, timeout=60, check=False,
        )
        if result.returncode or not output.exists():
            raise RuntimeError(
                "Speech synthesis failed. On Windows, check that a system voice "
                "is installed and pyttsx3 is installed in this virtual environment."
            )
        with wave.open(str(output), "rb") as recording:
            if not recording.getnframes():
                raise RuntimeError("The system voice generated an empty recording.")
        return output.read_bytes()
