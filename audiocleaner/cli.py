import typer
from pathlib import Path

from audiocleaner.config import load_profile
from audiocleaner.io import load_audio, save_audio
from audiocleaner.pipeline_factory import build_pipeline

app = typer.Typer(
    name="audiocleaner",
    help="Offline audio cleaning pipeline",
)


@app.command()
def clean(
    file: Path,
    profile: Path = Path("profiles/child_story.yaml"),
):
    """
    Clean an audio file.
    """

    config = load_profile(profile)

    pipeline = build_pipeline(config)

    audio = load_audio(file)

    cleaned = pipeline.run(audio)

    output = file.with_name(
        f"{file.stem}_cleaned.wav"
    )

    save_audio(
        cleaned,
        output,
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