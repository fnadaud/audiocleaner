from pedalboard import HighShelfFilter, PeakFilter

from audiocleaner.audio import AudioBuffer
from audiocleaner.effects.base import AudioEffect
from audiocleaner.effects.board import run_plugins
from audiocleaner.effects.registry import register_effect


@register_effect("eq")
class VoiceEqEffect(AudioEffect):
    """
    Voice equalizer with three bands:
    - mud: cut around 300 Hz to remove the boxy, "cardboard" sound
    - presence: boost around 4 kHz for clarity
    - air: high shelf above 10 kHz for brightness
    """

    def __init__(
        self,
        mud_hz: float = 300.0,
        mud_db: float = -3.0,
        presence_hz: float = 4000.0,
        presence_db: float = 2.5,
        air_hz: float = 10000.0,
        air_db: float = 2.0,
    ):
        self.filters = [
            PeakFilter(cutoff_frequency_hz=mud_hz, gain_db=mud_db, q=1.0),
            PeakFilter(cutoff_frequency_hz=presence_hz, gain_db=presence_db, q=0.8),
            HighShelfFilter(cutoff_frequency_hz=air_hz, gain_db=air_db),
        ]

    def apply(
        self,
        audio: AudioBuffer,
    ) -> AudioBuffer:
        return run_plugins(audio, *self.filters)
