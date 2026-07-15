from audiocleaner.config import ProfileConfig
from audiocleaner.effects.noop import NoOpEffect
from audiocleaner.pipeline import Pipeline


def build_pipeline(
    config: ProfileConfig,
) -> Pipeline:

    effects = []

    for name, effect_config in config.effects.items():

        if not effect_config.enabled:
            continue

        # temporaire
        effects.append(NoOpEffect())

    return Pipeline(effects)