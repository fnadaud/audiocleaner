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

        for effect in self.effects:
            audio = effect.apply(audio)

        return audio