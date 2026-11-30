from pathlib import Path

from pydub import AudioSegment

from audiocleaner.profiles import PROJECT_DIR

ASSETS_DIR = PROJECT_DIR / "assets" / "ambiences"


def ambience_path(theme: str) -> Path:
    path = ASSETS_DIR / f"{theme}.mp3"

    if not path.exists():
        available = ", ".join(sorted(p.stem for p in ASSETS_DIR.glob("*.mp3")))
        raise FileNotFoundError(f"Unknown ambience '{theme}' (available: {available})")

    return path


def apply_ambience(
    voice: AudioSegment,
    theme: str,
    volume_db: float = -22,
) -> AudioSegment:

    ambience = AudioSegment.from_mp3(ambience_path(theme))

    while len(ambience) < len(voice):
        ambience += ambience

    ambience = ambience[: len(voice)]

    ambience = ambience + volume_db

    ambience = ambience.fade_in(3000)
    ambience = ambience.fade_out(5000)

    return ambience.overlay(voice)
