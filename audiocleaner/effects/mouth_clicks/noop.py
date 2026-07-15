from audiocleaner.audio import AudioBuffer
from audiocleaner.effects.mouth_clicks.base import (
    MouthClickRemovalEffect,
)
from audiocleaner.effects.registry import register_effect


@register_effect("mouth_clicks_noop")
class NoOpMouthClicks(MouthClickRemovalEffect):
    """
    Does nothing.
    Used as a baseline.
    """

    def apply(
        self,
        audio: AudioBuffer,
    ) -> AudioBuffer:

        return audio