from pathlib import Path

import yaml


PROFILE_DIR = Path("profiles")


def load_profile(name: str) -> dict:
    path = PROFILE_DIR / f"{name}.yaml"

    if not path.exists():
        raise FileNotFoundError(
            f"Profile not found: {name}"
        )

    with path.open(
        "r",
        encoding="utf-8",
    ) as file:
        return yaml.safe_load(file)


def list_profiles() -> list[str]:
    if not PROFILE_DIR.exists():
        return []

    return sorted(
        p.stem
        for p in PROFILE_DIR.glob("*.yaml")
    )