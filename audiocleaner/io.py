from pathlib import Path

import soundfile as sf

from audiocleaner.audio import AudioBuffer


def load_audio(path: Path) -> AudioBuffer:
    """
    Load an audio file into an AudioBuffer.
    """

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
    Save an AudioBuffer as a WAV file.
    """

    sf.write(
        path,
        audio.samples,
        audio.sample_rate,
        subtype="PCM_24",
    )