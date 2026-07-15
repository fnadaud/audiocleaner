import numpy as np

from audiocleaner.audio import AudioBuffer
from audiocleaner.effects.mastering import HighPassFilterEffect


def test_high_pass_keeps_audio_length():

    samples = np.zeros(48000)

    audio = AudioBuffer(
        samples=samples,
        sample_rate=48000,
    )

    effect = HighPassFilterEffect()

    result = effect.apply(audio)

    assert len(result.samples) == len(samples)