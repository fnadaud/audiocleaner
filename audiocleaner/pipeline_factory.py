from audiocleaner.config import ProfileConfig
from audiocleaner.effects.mastering import (
    HighPassFilterEffect,
    LoudnessEffect,
)
from audiocleaner.pipeline import Pipeline


def build_pipeline(
    config: ProfileConfig,
) -> Pipeline:

    effects = []

    for name, effect_config in config.effects.items():

        if not effect_config.enabled:
            continue

        if name == "mastering":
            effects.append(
                HighPassFilterEffect()
            )

            effects.append(
                LoudnessEffect()
            )

    return Pipeline(effects)