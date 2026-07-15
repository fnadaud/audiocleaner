from pathlib import Path

import yaml
from pydantic import BaseModel, ConfigDict


class EffectConfig(BaseModel):
    enabled: bool = True

    model_config = ConfigDict(
        extra="allow"
    )


class ProfileConfig(BaseModel):
    name: str
    effects: dict[str, EffectConfig]


def load_profile(path: Path) -> ProfileConfig:
    with path.open("r", encoding="utf-8") as file:
        data = yaml.safe_load(file)

    return ProfileConfig(**data)