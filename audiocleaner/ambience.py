from pathlib import Path

from pydub import AudioSegment

ASSETS_DIR = Path("assets/ambiences")

def apply_ambience(
    voice: AudioSegment,
    theme: str,
    volume_db: float = -22,
) -> AudioSegment:

    ambience_path = ASSETS_DIR / f"{theme}.mp3"

    if not ambience_path.exists():
        raise FileNotFoundError(
            f"Unknown ambience '{theme}'"
        )

    ambience = AudioSegment.from_mp3(
        ambience_path
    )

    while len(ambience) < len(voice):
        ambience += ambience

    ambience = ambience[: len(voice)]

    ambience = ambience + volume_db

    ambience = ambience.fade_in(3000)
    ambience = ambience.fade_out(5000)

    return ambience.overlay(voice)