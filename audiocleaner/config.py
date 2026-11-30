from pathlib import Path

import yaml
from pydantic import BaseModel, ConfigDict


class AmbienceConfig(BaseModel):
    enabled: bool = False
    theme: str = "forest"
    volume_db: float = -22.0

class EffectConfig(BaseModel):
    enabled: bool = True

    model_config = ConfigDict(
        extra="allow"
    )


class ProfileConfig(BaseModel):
    name: str
    effects: dict[str, EffectConfig]
    ambience: AmbienceConfig = AmbienceConfig()


def load_profile(path: Path) -> ProfileConfig:
    with path.open("r", encoding="utf-8") as file:
        data = yaml.safe_load(file)

    return ProfileConfig(**data)