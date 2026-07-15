from collections.abc import Callable
from importlib import import_module
from pkgutil import walk_packages

from audiocleaner.effects.base import AudioEffect
import audiocleaner.effects


_EFFECTS: dict[str, Callable[[], AudioEffect]] = {}

_loaded = False


def register_effect(
    name: str,
):
    """
    Decorator used by effects to register themselves.
    """

    def decorator(
        factory: Callable[[], AudioEffect],
    ):
        _EFFECTS[name] = factory
        return factory

    return decorator


def discover_effects() -> None:
    """
    Automatically import every module inside effects package.
    """

    global _loaded

    if _loaded:
        return

    package = audiocleaner.effects

    for module in walk_packages(
        package.__path__,
        package.__name__ + ".",
    ):
        import_module(module.name)

    _loaded = True


def create_effect(
    name: str,
    params: dict | None = None,
) -> AudioEffect:

    discover_effects()

    if name not in _EFFECTS:
        raise ValueError(
            f"Unknown effect: {name}"
        )

    params = params or {}

    return _EFFECTS[name](**params)