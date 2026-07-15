from pathlib import Path

import yaml
from pydantic import BaseModel


class EffectConfig(BaseModel):
    enabled: bool = True


class ProfileConfig(BaseModel):
    name: str
    effects: dict[str, EffectConfig]


def load_profile(path: Path) -> ProfileConfig:
    with path.open("r") as file:
        data = yaml.safe_load(file)

    return ProfileConfig(**data)