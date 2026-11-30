import numpy as np
from scipy.ndimage import uniform_filter1d

from audiocleaner.audio import AudioBuffer
from audiocleaner.effects.base import AudioEffect
from audiocleaner.effects.registry import register_effect


@register_effect("compressor")
class CompressorEffect(AudioEffect):

    def __init__(
        self,
        threshold_db: float = -18.0,
        ratio: float = 2.5,
        makeup_db: float = 2.0,
        window_ms: float = 20,
    ):
        self.threshold_db = threshold_db
        self.ratio = ratio
        self.makeup_db = makeup_db
        self.window_ms = window_ms

    def apply(
        self,
        audio: AudioBuffer,
    ) -> AudioBuffer:

        samples = audio.samples

        window = int(
            audio.sample_rate
            *
            self.window_ms
            /
            1000
        )

        window = max(window, 1)

        rms = np.sqrt(
            uniform_filter1d(
                samples ** 2,
                size=window,
                axis=0,
            )
            +
            1e-10
        )

        rms_db = 20 * np.log10(rms)

        gain_reduction_db = np.zeros_like(
            rms_db
        )

        mask = rms_db > self.threshold_db

        gain_reduction_db[mask] = (
            self.threshold_db
            +
            (
                rms_db[mask]
                -
                self.threshold_db
            )
            /
            self.ratio
            -
            rms_db[mask]
        )

        gain = 10 ** (
            (
                gain_reduction_db
                +
                self.makeup_db
            )
            /
            20
        )

        compressed = samples * gain

        return AudioBuffer(
            samples=compressed.astype(
                np.float32
            ),
            sample_rate=audio.sample_rate,
        )