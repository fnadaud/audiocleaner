import numpy as np

from audiocleaner.audio import AudioBuffer
from audiocleaner.pipeline import Pipeline
from audiocleaner.effects.base import AudioEffect


class DummyEffect(AudioEffect):

    def apply(self, audio: AudioBuffer) -> AudioBuffer:
        return AudioBuffer(
            samples=audio.samples * 2,
            sample_rate=audio.sample_rate,
        )


def test_pipeline_applies_effects():

    audio = AudioBuffer(
        samples=np.array([1, 2, 3]),
        sample_rate=48000,
    )

    pipeline = Pipeline(
        effects=[
            DummyEffect(),
        ]
    )

    result = pipeline.run(audio)

    assert result.samples.tolist() == [2, 4, 6]
    assert result.sample_rate == 48000