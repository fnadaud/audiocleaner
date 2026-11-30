import numpy as np
from scipy.ndimage import uniform_filter1d
from scipy.signal import butter, sosfiltfilt

from audiocleaner.audio import AudioBuffer
from audiocleaner.effects.base import AudioEffect
from audiocleaner.effects.registry import register_effect


@register_effect("de_esser")
class DeEsserEffect(AudioEffect):
    """
    Soften harsh "s" and "ch" sounds: the band above frequency_hz is turned down
    only while it is louder than threshold_db. The rest of the voice is untouched.
    """

    def __init__(
        self,
        frequency_hz: float = 5500.0,
        threshold_db: float = -30.0,
        max_reduction_db: float = 8.0,
    ):
        self.frequency_hz = frequency_hz
        self.threshold_db = threshold_db
        self.max_reduction_db = max_reduction_db

    def apply(
        self,
        audio: AudioBuffer,
    ) -> AudioBuffer:

        samples = audio.samples
        sos = butter(4, self.frequency_hz, btype="lowpass", fs=audio.sample_rate, output="sos")

        # Zero-phase filter, so low + high adds back up to exactly the original signal
        low = sosfiltfilt(sos, samples, axis=0)
        high = samples - low

        window = max(int(audio.sample_rate * 0.005), 1)
        envelope = np.sqrt(uniform_filter1d(high**2, window, axis=0) + 1e-12)

        if envelope.ndim == 2:
            envelope = envelope.max(axis=1, keepdims=True)  # same reduction on all channels

        over_db = 20 * np.log10(envelope) - self.threshold_db
        reduction_db = np.clip(over_db, 0, self.max_reduction_db)
        reduction_db = uniform_filter1d(reduction_db, window * 4, axis=0)  # no clicks

        out = low + high * 10 ** (-reduction_db / 20)

        return AudioBuffer(
            samples=out.astype(np.float32),
            sample_rate=audio.sample_rate,
        )
