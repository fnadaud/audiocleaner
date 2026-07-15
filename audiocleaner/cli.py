import typer
from pathlib import Path

from audiocleaner.config import load_profile
from audiocleaner.io import load_audio, save_audio
from audiocleaner.pipeline_factory import build_pipeline
from audiocleaner.profiles import list_profiles
from audiocleaner.logging_config import setup_logging

app = typer.Typer(
    name="audiocleaner",
    help="Offline audio cleaning pipeline",
)


@app.command()
def clean(
    file: Path,
    profile: Path = typer.Option(
        Path("profiles/child_story.yaml"),
        "--profile",
        "-p",
    ),
):
    """
    Clean an audio file.
    """
    setup_logging()

    if not profile.exists():
        raise typer.BadParameter(
            f"Profile not found: {profile}"
        )

    config = load_profile(profile)

    pipeline = build_pipeline(config)

    audio = load_audio(file)

    cleaned = pipeline.run(audio)

    output = file.with_name(
        f"{file.stem}_cleaned.mp3"
    )

    save_audio(
        cleaned,
        output,
        ambience=config.ambience,
    )

    typer.echo(
        f"Created {output}"
    )

@app.command()
def version():
    """
    Display version.
    """
    typer.echo("audiocleaner 0.1.0")


if __name__ == "__main__":
    app()

@app.command()
def profiles():

    for profile in list_profiles():
        typer.echo(profile)