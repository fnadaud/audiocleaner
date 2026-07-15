from audiocleaner.audio import AudioBuffer
from audiocleaner.effects.base import AudioEffect


class NoOpEffect(AudioEffect):
    """
    Effect that does nothing.
    Useful for testing the pipeline.
    """

    def apply(
        self,
        audio: AudioBuffer,
    ) -> AudioBuffer:
        return audio