from abc import ABC, abstractmethod

from audiocleaner.audio import AudioBuffer


class AudioEffect(ABC):
    """Base class for every audio effect."""

    @abstractmethod
    def apply(
        self,
        audio: AudioBuffer,
    ) -> AudioBuffer:
        """Apply the effect."""