from pathlib import Path
import tempfile

import soundfile as sf
from pydub import AudioSegment

from audiocleaner.audio import AudioBuffer
from audiocleaner.ambience import apply_ambience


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
    ambience=None,
) -> None:
    """
    Save an AudioBuffer as an MP3 file.
    """
    print("Ambience:", ambience)

    with tempfile.NamedTemporaryFile(
        suffix=".wav"
    ) as tmp:

        sf.write(
            tmp.name,
            audio.samples,
            audio.sample_rate,
            subtype="PCM_24",
        )

        voice = AudioSegment.from_wav(tmp.name)

        if ambience is not None and ambience.enabled:
            voice = apply_ambience(
                voice,
                theme=ambience.theme,
                volume_db=ambience.volume_db,
            )

        voice.export(
            path,
            format="mp3",
            bitrate="192k",
        )