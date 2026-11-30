import numpy as np
import pytest

from audiocleaner.audio import AudioBuffer
from audiocleaner.effects.registry import create_effect


@pytest.mark.parametrize(
    "name",
    [
        "high_pass", "noise_reduction", "eq", "compressor",
        "mouth_clicks", "de_esser", "expander", "limiter",
    ],
)
def test_stereo_channel_matches_mono_processing(name):
    rng = np.random.default_rng(0)
    left = rng.uniform(-0.5, 0.5, 48000).astype(np.float32)
    stereo = np.stack([left, np.zeros_like(left)], axis=1)

    effect = create_effect(name)
    mono_result = effect.apply(AudioBuffer(left, 48000)).samples
    stereo_result = effect.apply(AudioBuffer(stereo, 48000)).samples

    assert stereo_result.shape == stereo.shape
    np.testing.assert_allclose(stereo_result[:, 0], mono_result, atol=1e-5)
