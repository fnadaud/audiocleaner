from pedalboard import Compressor, Gain

from audiocleaner.audio import AudioBuffer
from audiocleaner.effects.base import AudioEffect
from audiocleaner.effects.board import run_plugins
from audiocleaner.effects.registry import register_effect


@register_effect("compressor")
class CompressorEffect(AudioEffect):
    """
    Even out the voice: loud parts are turned down, then everything is raised by makeup_db.
    """

    def __init__(
        self,
        threshold_db: float = -18.0,
        ratio: float = 2.5,
        attack_ms: float = 5.0,
        release_ms: float = 80.0,
        makeup_db: float = 2.0,
    ):
        self.compressor = Compressor(
            threshold_db=threshold_db,
            ratio=ratio,
            attack_ms=attack_ms,
            release_ms=release_ms,
        )
        self.makeup = Gain(gain_db=makeup_db)

    def apply(
        self,
        audio: AudioBuffer,
    ) -> AudioBuffer:
        return run_plugins(audio, self.compressor, self.makeup)
