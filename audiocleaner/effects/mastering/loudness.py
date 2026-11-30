import pyloudnorm as pyln

from audiocleaner.audio import AudioBuffer
from audiocleaner.effects.base import AudioEffect
from audiocleaner.effects.registry import register_effect


@register_effect("leveler")  # early in the chain: same input level whatever the mic
@register_effect("loudness")  # at the end: final target for the platform
class LoudnessEffect(AudioEffect):
    """
    Normalize audio loudness using EBU R128.
    """

    def __init__(
        self,
        target_lufs: float = -18.0,
    ):
        self.target_lufs = target_lufs

    def apply(
        self,
        audio: AudioBuffer,
    ) -> AudioBuffer:

        meter = pyln.Meter(
            audio.sample_rate
        )

        loudness = meter.integrated_loudness(
            audio.samples
        )

        if loudness == float("-inf"):  # silence: no gain can reach the target
            return audio

        normalized = pyln.normalize.loudness(
            audio.samples,
            loudness,
            self.target_lufs,
        )

        return AudioBuffer(
            samples=normalized,
            sample_rate=audio.sample_rate,
        )