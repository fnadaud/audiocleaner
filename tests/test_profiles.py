import pytest

from audiocleaner.config import load_profile
from audiocleaner.effects.registry import create_effect
from audiocleaner.pipeline_factory import build_pipeline
from audiocleaner.profiles import list_profiles, resolve_profile


@pytest.mark.parametrize("name", list_profiles())
def test_bundled_profiles_build(name):
    build_pipeline(load_profile(resolve_profile(name)))


def test_unknown_profile_lists_available():
    with pytest.raises(FileNotFoundError, match="podcast"):
        resolve_profile("nope")


def test_bad_effect_option_is_reported():
    with pytest.raises(ValueError, match="compressor"):
        create_effect("compressor", {"treshold_db": -20})
