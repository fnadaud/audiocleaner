import numpy as np
from scipy.signal import butter, sosfilt

from audiocleaner.audio import AudioBuffer
from audiocleaner.effects.base import AudioEffect
from audiocleaner.effects.registry import register_effect


@register_effect("high_pass")
class HighPassFilterEffect(AudioEffect):
    """
    Remove low frequencies below a cutoff frequency.
    """

    def __init__(
        self,
        cutoff_hz: float = 80.0,
        order: int = 4,
    ):
        self.cutoff_hz = cutoff_hz
        self.order = order

    def apply(
        self,
        audio: AudioBuffer,
    ) -> AudioBuffer:

        nyquist = audio.sample_rate / 2

        normalized_cutoff = (
            self.cutoff_hz / nyquist
        )

        sos = butter(
            self.order,
            normalized_cutoff,
            btype="highpass",
            output="sos",
        )

        filtered = sosfilt(
            sos,
            audio.samples,
            axis=0,
        )

        return AudioBuffer(
            samples=filtered.astype(np.float32),
            sample_rate=audio.sample_rate,
        )