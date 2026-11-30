from pathlib import Path

# shortcut: profiles/ and assets/ live next to the package, so this only works from a
# source checkout (uv run); move them into the package if it is ever installed as a wheel.
PROJECT_DIR = Path(__file__).resolve().parent.parent
PROFILE_DIR = PROJECT_DIR / "profiles"


def resolve_profile(name_or_path: str) -> Path:
    """Accept a profile name (e.g. "podcast") or a path to a YAML file."""
    path = Path(name_or_path)

    if path.suffix not in (".yaml", ".yml"):
        path = PROFILE_DIR / f"{name_or_path}.yaml"

    if not path.exists():
        available = ", ".join(list_profiles())
        raise FileNotFoundError(
            f"Profile not found: {name_or_path} (available: {available})"
        )

    return path


def list_profiles() -> list[str]:
    return sorted(p.stem for p in PROFILE_DIR.glob("*.yaml"))
