from math import gcd
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy.ndimage import uniform_filter1d
from scipy.signal import resample_poly

from audiocleaner.audio import AudioBuffer
from audiocleaner.effects.base import AudioEffect
from audiocleaner.effects.registry import register_effect
from audiocleaner.profiles import PROJECT_DIR

ASSETS_DIR = PROJECT_DIR / "assets" / "ambiences"


def ambience_path(theme: str) -> Path:
    path = ASSETS_DIR / f"{theme}.mp3"

    if not path.exists():
        available = ", ".join(sorted(p.stem for p in ASSETS_DIR.glob("*.mp3")))
        raise FileNotFoundError(f"Unknown ambience '{theme}' (available: {available})")

    return path


@register_effect("ambience")
class AmbienceEffect(AudioEffect):
    """
    Mix a looping background sound (assets/ambiences/<theme>.mp3) under the voice.

    The background is turned down by duck_db while the voice is speaking, and
    comes back up in the pauses. Put it before loudness and limiter.
    """

    def __init__(
        self,
        theme: str = "forest",
        volume_db: float = -22.0,
        duck_db: float = 6.0,
        fade_in_s: float = 3.0,
        fade_out_s: float = 5.0,
    ):
        self.path = ambience_path(theme)  # unknown theme fails before any processing
        self.volume_db = volume_db
        self.duck_db = duck_db
        self.fade_in_s = fade_in_s
        self.fade_out_s = fade_out_s

    def apply(
        self,
        audio: AudioBuffer,
    ) -> AudioBuffer:

        rate = audio.sample_rate
        length = len(audio.samples)

        bed, bed_rate = sf.read(self.path, dtype="float32", always_2d=True)
        bed = bed.mean(axis=1)

        if bed_rate != rate:
            common = gcd(bed_rate, rate)
            bed = resample_poly(bed, rate // common, bed_rate // common)

        bed = np.resize(bed, length) * 10 ** (self.volume_db / 20)  # resize loops the sound

        fade_in = min(int(self.fade_in_s * rate), length)
        fade_out = min(int(self.fade_out_s * rate), length)
        bed[:fade_in] *= np.linspace(0, 1, fade_in)
        bed[length - fade_out :] *= np.linspace(1, 0, fade_out)

        bed *= self._duck_gain(audio)

        voice = audio.samples
        mix = voice + (bed[:, None] if voice.ndim == 2 else bed)

        return AudioBuffer(
            samples=mix.astype(np.float32),
            sample_rate=rate,
        )

    def _duck_gain(self, audio: AudioBuffer) -> np.ndarray:
        """1.0 in the pauses, lower while the voice speaks, with smooth transitions."""
        voice = audio.samples
        if voice.ndim == 2:
            voice = np.abs(voice).max(axis=1)

        window = max(int(audio.sample_rate * 0.3), 1)
        level_db = 10 * np.log10(uniform_filter1d(voice.astype(np.float64) ** 2, window) + 1e-12)

        # "Speaking" = within 25 dB of the loud parts of the voice, whatever the input level
        speaking = level_db > np.percentile(level_db, 95) - 25

        gain = np.where(speaking, 10 ** (-self.duck_db / 20), 1.0)

        return uniform_filter1d(gain, window * 2)
