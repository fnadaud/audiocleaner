import numpy as np
from scipy.signal import find_peaks

from audiocleaner.audio import AudioBuffer
from audiocleaner.effects.base import AudioEffect
from audiocleaner.effects.registry import register_effect


@register_effect("mouth_clicks")
class BasicMouthClicks(AudioEffect):
    """
    Basic mouth click removal.

    Detects short impulsive noises and replaces them
    by local interpolation.
    """

    def __init__(
        self,
        threshold: float = 5.0,
        window_ms: float = 3.0,
    ):
        self.threshold = threshold
        self.window_ms = window_ms

    def apply(
        self,
        audio: AudioBuffer,
    ) -> AudioBuffer:

        samples = audio.samples.copy()

        clicks = self._detect_clicks(
            samples,
            audio.sample_rate,
        )

        for index in clicks:
            self._repair(
                samples,
                index,
                audio.sample_rate,
            )

        return AudioBuffer(
            samples=samples.astype(
                np.float32
            ),
            sample_rate=audio.sample_rate,
        )

    def _detect_clicks(
        self,
        samples,
        sample_rate,
    ):

        derivative = np.abs(
            np.diff(samples, axis=0)
        )

        if derivative.ndim == 2:
            derivative = derivative.max(axis=1)

        peaks, properties = find_peaks(
            derivative,
            height=self.threshold
            *
            np.std(derivative),
        )

        return peaks


    def _repair(
        self,
        samples,
        index,
        sample_rate,
    ):

        window = int(
            sample_rate
            *
            self.window_ms
            /
            1000
        )

        start = max(
            0,
            index - window,
        )

        end = min(
            len(samples),
            index + window,
        )

        if start == 0 or end >= len(samples):
            return

        left = samples[start]
        right = samples[end]

        samples[start:end] = np.linspace(
            left,
            right,
            end - start,
        )