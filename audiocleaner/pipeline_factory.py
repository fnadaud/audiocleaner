from audiocleaner.pipeline import Pipeline
from audiocleaner.effects.registry import create_effect


def build_pipeline(config) -> Pipeline:

    effects = []

    for name, options in config.effects.items():

        if not options.enabled:
            continue

        params = {
            key: value
            for key, value in options.model_dump().items()
            if key != "enabled"
            and value is not None
        }

        effects.append(
            create_effect(
                name,
                params,
            )
        )

    return Pipeline(effects)