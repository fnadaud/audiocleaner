import numpy as np
from pedalboard import Pedalboard, Plugin

from audiocleaner.audio import AudioBuffer


def run_plugins(audio: AudioBuffer, *plugins: Plugin) -> AudioBuffer:
    """Run pedalboard plugins on an AudioBuffer.

    AudioBuffer stores (samples,) or (samples, channels); pedalboard wants (channels, samples).
    """
    samples = audio.samples.astype(np.float32)
    stereo = samples.ndim == 2

    out = Pedalboard(list(plugins))(samples.T if stereo else samples, audio.sample_rate)

    return AudioBuffer(
        samples=out.T if stereo else out,
        sample_rate=audio.sample_rate,
    )
