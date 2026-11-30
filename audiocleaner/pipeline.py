import logging

from audiocleaner.audio import AudioBuffer
from audiocleaner.effects.base import AudioEffect


class Pipeline:

    def __init__(
        self,
        effects: list[AudioEffect],
    ):
        self.effects = effects

    def run(
        self,
        audio: AudioBuffer,
    ) -> AudioBuffer:

        logger = logging.getLogger(__name__)

        for effect in self.effects:
            name = effect.__class__.__name__

            logger.info(
                "Starting effect: %s",
                name,
            )

            audio = effect.apply(audio)

            logger.info(
                "Finished effect: %s",
                name,
            )

        return audio