import numpy as np
import pyloudnorm as pyln

from audiocleaner.audio import AudioBuffer
from audiocleaner.config import load_profile
from audiocleaner.effects.registry import create_effect
from audiocleaner.pipeline_factory import build_pipeline
from audiocleaner.profiles import resolve_profile

RATE = 48000


def db(x):
    return 20 * np.log10(np.sqrt(np.mean(np.square(x))) + 1e-12)


def fake_voice(seconds=20, level=0.05, noise=0.001):
    """Bursts of 200 Hz tone + sibilant-like noise (the "voice"), with pauses, over a hiss."""
    rng = np.random.default_rng(1)
    t = np.arange(seconds * RATE) / RATE
    talking = (t % 2) < 1.2  # 1.2 s of speech, 0.8 s pause
    voice = level * np.sin(2 * np.pi * 200 * t) * talking
    return (voice + noise * rng.standard_normal(len(t))).astype(np.float32), talking


def test_profiles_hit_loudness_target_without_clipping():
    samples, _ = fake_voice()
    meter = pyln.Meter(RATE)

    for name, target in [("podcast", -16), ("voice_over", -14), ("child_story", -18)]:
        out = build_pipeline(load_profile(resolve_profile(name))).run(AudioBuffer(samples, RATE))
        assert abs(meter.integrated_loudness(out.samples) - target) < 0.5, name
        assert np.abs(out.samples).max() <= 10 ** (-1.5 / 20) + 1e-4, name


def test_limiter_caps_peaks_and_leaves_quiet_parts_alone():
    samples = np.full(RATE, 0.1, dtype=np.float32)
    samples[RATE // 2] = 1.5  # one big peak

    out = create_effect("limiter", {"threshold_db": -1.5}).apply(AudioBuffer(samples, RATE))

    assert np.abs(out.samples).max() <= 10 ** (-1.5 / 20) + 1e-6
    np.testing.assert_allclose(out.samples[: RATE // 4], 0.1)


def test_noise_reduction_lowers_hiss_but_keeps_voice():
    samples, talking = fake_voice()

    out = create_effect("noise_reduction").apply(AudioBuffer(samples, RATE)).samples

    assert db(out[~talking]) < db(samples[~talking]) - 10  # pauses much quieter
    assert db(out[talking]) > db(samples[talking]) - 1  # voice barely touched


def test_de_esser_only_turns_down_loud_high_frequencies():
    t = np.arange(RATE) / RATE
    low = 0.3 * np.sin(2 * np.pi * 200 * t)
    hiss = 0.3 * np.sin(2 * np.pi * 8000 * t)

    effect = create_effect("de_esser", {"threshold_db": -30})

    np.testing.assert_allclose(
        effect.apply(AudioBuffer(low.astype(np.float32), RATE)).samples, low, atol=1e-3
    )
    assert db(effect.apply(AudioBuffer(hiss.astype(np.float32), RATE)).samples) < db(hiss) - 5


def test_ambience_ducks_under_the_voice():
    samples, talking = fake_voice(level=0.3, noise=0)

    out = create_effect("ambience", {"duck_db": 10}).apply(AudioBuffer(samples, RATE)).samples
    bed = out - samples

    assert out.shape == samples.shape
    middle = slice(5 * RATE, 15 * RATE)  # away from the fades
    assert db(bed[middle][talking[middle]]) < db(bed[middle][~talking[middle]]) - 5
