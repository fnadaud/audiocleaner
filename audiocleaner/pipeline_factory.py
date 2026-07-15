from audiocleaner.config import ProfileConfig
from audiocleaner.effects.registry import create_effect
from audiocleaner.pipeline import Pipeline


def build_pipeline(
    config: ProfileConfig,
) -> Pipeline:

    effects = []

    for name, effect_config in config.effects.items():

        if not effect_config.enabled:
            continue

        effects.append(
            create_effect(name)
        )

    return Pipeline(effects)