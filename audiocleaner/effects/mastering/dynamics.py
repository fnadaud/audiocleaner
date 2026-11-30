import numpy as np
from pedalboard import NoiseGate
from scipy.ndimage import minimum_filter1d, uniform_filter1d

from audiocleaner.audio import AudioBuffer
from audiocleaner.effects.base import AudioEffect
from audiocleaner.effects.board import run_plugins
from audiocleaner.effects.registry import register_effect


@register_effect("expander")
class ExpanderEffect(AudioEffect):
    """
    Gently turn down the quiet parts between sentences (breaths, room noise).
    A low ratio keeps it natural instead of cutting to dead silence.
    """

    def __init__(
        self,
        threshold_db: float = -50.0,
        ratio: float = 1.5,
        attack_ms: float = 2.0,
        release_ms: float = 250.0,
    ):
        self.gate = NoiseGate(
            threshold_db=threshold_db,
            ratio=ratio,
            attack_ms=attack_ms,
            release_ms=release_ms,
        )

    def apply(
        self,
        audio: AudioBuffer,
    ) -> AudioBuffer:
        return run_plugins(audio, self.gate)


@register_effect("limiter")
class LimiterEffect(AudioEffect):
    """
    Keep every peak under threshold_db so the file never clips. Put it last.

    Look-ahead limiter: only the peaks above the ceiling are turned down, the rest is
    untouched, so the loudness set just before stays the same. (pedalboard's Limiter
    is not used: it also raises the whole signal by several dB.)
    """

    def __init__(
        self,
        threshold_db: float = -1.5,
        lookahead_ms: float = 5.0,
    ):
        self.ceiling = 10 ** (threshold_db / 20)
        self.lookahead_ms = lookahead_ms

    def apply(
        self,
        audio: AudioBuffer,
    ) -> AudioBuffer:

        samples = audio.samples
        peak = np.abs(samples) if samples.ndim == 1 else np.abs(samples).max(axis=1)

        # Gain needed at each sample to stay under the ceiling
        gain = np.minimum(1.0, self.ceiling / np.maximum(peak, 1e-12))

        # Start turning down before each peak and smooth the change. The minimum over
        # 2*w then the average over w keeps every sample at or below its needed gain.
        w = max(int(audio.sample_rate * self.lookahead_ms / 1000), 1)
        gain = minimum_filter1d(gain, 2 * w + 1)
        gain = uniform_filter1d(gain, w)

        out = samples * (gain if samples.ndim == 1 else gain[:, None])

        return AudioBuffer(
            samples=out.astype(np.float32),
            sample_rate=audio.sample_rate,
        )
