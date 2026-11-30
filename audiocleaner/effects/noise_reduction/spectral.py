import noisereduce
import numpy as np

from audiocleaner.audio import AudioBuffer
from audiocleaner.effects.base import AudioEffect
from audiocleaner.effects.registry import register_effect


@register_effect("noise_reduction")
class SpectralNoiseReduction(AudioEffect):
    """
    Remove steady background noise (hiss, hum, fan) without AI.

    The noise is learned from the quietest moments of the file (pauses between
    sentences), then removed frequency by frequency. strength goes from 0 (nothing)
    to 1 (all); high values can sound "watery".
    """

    def __init__(
        self,
        strength: float = 0.8,
    ):
        self.strength = strength

    def apply(
        self,
        audio: AudioBuffer,
    ) -> AudioBuffer:

        samples = audio.samples

        if samples.ndim == 1:
            cleaned = self._reduce(samples, audio.sample_rate)
        else:
            cleaned = np.stack(
                [self._reduce(channel, audio.sample_rate) for channel in samples.T],
                axis=1,
            )

        return AudioBuffer(
            samples=cleaned.astype(np.float32),
            sample_rate=audio.sample_rate,
        )

    def _reduce(self, samples: np.ndarray, sample_rate: int) -> np.ndarray:
        return noisereduce.reduce_noise(
            y=samples,
            y_noise=_quietest_part(samples, sample_rate),
            sr=sample_rate,
            stationary=True,
            prop_decrease=self.strength,
        )


def _quietest_part(samples: np.ndarray, sample_rate: int) -> np.ndarray:
    """The quietest 10% of the file (in 50 ms frames, at least 1 s), stuck together.

    Without this, noisereduce learns the "noise" from the whole file, voice included,
    and turns the voice down as much as the noise.
    """
    frame = int(sample_rate * 0.05)
    count = len(samples) // frame
    frames = samples[: count * frame].reshape(count, frame)

    energy = (frames.astype(np.float64) ** 2).mean(axis=1)
    keep = max(count // 10, min(count, 20))

    return frames[np.sort(np.argsort(energy)[:keep])].ravel()
