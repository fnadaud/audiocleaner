import tempfile
from pathlib import Path

import soundfile as sf
from pydub import AudioSegment

from audiocleaner.audio import AudioBuffer


def load_audio(path: Path) -> AudioBuffer:
    samples, sample_rate = sf.read(
        path,
        always_2d=False,
        dtype="float32",
    )

    return AudioBuffer(
        samples=samples,
        sample_rate=sample_rate,
    )


def save_audio(
    audio: AudioBuffer,
    path: Path,
) -> None:
    """
    Save an AudioBuffer as an MP3 file.
    """
    with tempfile.NamedTemporaryFile(
        suffix=".wav"
    ) as tmp:

        sf.write(
            tmp.name,
            audio.samples,
            audio.sample_rate,
            subtype="PCM_24",
        )

        AudioSegment.from_wav(tmp.name).export(
            path,
            format="mp3",
            bitrate="192k",
        )
