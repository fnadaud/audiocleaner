from pathlib import Path

import numpy as np

from audiocleaner.audio import AudioBuffer
from audiocleaner.io import load_audio, save_audio


def test_save_and_load_audio(tmp_path: Path):

    original = AudioBuffer(
        samples=np.zeros(48000),
        sample_rate=48000,
    )

    file = tmp_path / "test.mp3"

    save_audio(
        original,
        file,
    )

    loaded = load_audio(file)

    assert loaded.sample_rate == 48000
    assert loaded.channels == 1
    assert loaded.duration == 1